import os, unittest
from unittest.mock import patch
import prooflab as p

class TestProofLab(unittest.TestCase):
    def setUp(self):
        self.files={"src/Main.lean":["lemma exactFact : True := by trivial","second line"],
              "src/Else.lean":["another claim","third line"]}
    def test_select_and_pack(self):
        got=p.select(self.files,"exactFact",budget=90)
        self.assertEqual(got[0][0],"src/Main.lean")
        self.assertIn("1: lemma exactFact",p.pack(got))
    def test_fake_quote_and_wrong_line_rejected(self):
        rows=[("src/Main.lean",1,self.files["src/Main.lean"])]
        cit=[dict(path="src/Main.lean",start=1,end=1,quote="lemma exactFact"),
             dict(path="src/Main.lean",start=2,end=2,quote="lemma exactFact"),
             dict(path="src/Main.lean",start=1,end=1,quote="invented"),
             dict(path="src/Else.lean",start=1,end=1,quote="another claim")]
        kept=p.checked_citations(cit,rows)
        self.assertEqual(len(kept),1);self.assertTrue(kept[0]["url"].endswith("#L1-L1"))
    def test_transport(self):
        def fake(payload):
            self.assertEqual(payload["model"],p.MODEL)
            self.assertIn("FILE src/Else.lean",payload["input"])
            return {"text":'{"answer":"ok","uncertainty":"","citations":[]}',"usage":{"prompt_tokens":42}}
        out=p.ask(self.files,"test","full",fake)
        self.assertEqual(out["usage"]["prompt_tokens"],42)
        self.assertEqual(out["context_files"],2)
    def test_no_key(self):
        with patch.dict(os.environ,{},clear=True),self.assertRaisesRegex(ValueError,"SUBQ_API_KEY"):
            p.ask(self.files,"test","full")
    def test_no_cost_opt_in(self):
        with patch.dict(os.environ,{"SUBQ_API_KEY":"test"},clear=True),self.assertRaisesRegex(ValueError,"SUBQ_RUN_LIVE"):
            p.ask(self.files,"test","full")
if __name__=="__main__":unittest.main()
