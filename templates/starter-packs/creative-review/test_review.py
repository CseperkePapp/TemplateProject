"""Run with python test_review.py. No network or third party packages."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json, subprocess, sys, unittest, struct, zlib
from zipfile import ZipFile

class Starter(unittest.TestCase):
    def test_roundtrip(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            script=Path(__file__).resolve().with_name("review.py")
            def run(*args,fail=False):
                proc=subprocess.run([sys.executable,str(script),*args],cwd=root,capture_output=True)
                self.assertEqual(proc.returncode==0,not fail,proc.stderr)
            (root/"AGENTS.md").write_text("Existing rule\n")
            run("init","Example")
            work=root/"creative-review"
            script=work/"review.py"
            run("init","Other",fail=True)
            self.assertTrue((root/"AGENTS.md").read_text(encoding="utf8").startswith("Existing rule"))
            run("add","01","Example")
            run("add","01B","Planned")
            run("add","01","Duplicate",fail=True)
            run("add","../xx","Bad",fail=True)
            item=work/"items/01"
            (item/"TASK.md").write_text("PRIVATE")
            with ZipFile(root/"source.docx","w") as z:
                z.writestr("word/document.xml","<doc><p><t>Hello</t><br/><t>World</t></p></doc>")
            run("docx","source.docx","0","0","--id","01")
            self.assertEqual((item/"script.txt").read_text(),"Hello\nWorld")
            def chunk(k,data):
                return struct.pack(">I",len(data))+k+data+struct.pack(">I",zlib.crc32(k+data))
            data=b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",1,1,8,2,0,0,0))+chunk(b"IDAT",zlib.compress(b"\0\xaa\xbb\xcc"))+chunk(b"IEND",b"")
            (item/"v01/x.png").write_bytes(data)
            f=item/"item.json";spec=json.loads(f.read_text())
            spec.update(publish=True,summary="<script>bad()</script>",views=[dict(label=k,file="v01/x.png") for k in ["A","B"]])
            f.write_text(json.dumps(spec))
            run("check");run("build")
            book=work/"Review.html";body=book.read_bytes()
            self.assertNotIn(b"PRIVATE",body)
            self.assertNotIn(b"<script>bad()",body)
            self.assertEqual(body.count(b"data:image/png;base64,"),1)
            run("build");self.assertEqual(body,book.read_bytes())
            spec["views"][0]["file"]="../secret.jpg";f.write_text(json.dumps(spec))
            run("build",fail=True);self.assertEqual(body,book.read_bytes())
            run("handoff","01","Choose A or B","--checked","test")
            self.assertEqual(json.loads((work/"CURRENT-STATE.json").read_text())["next"],"Choose A or B")
if __name__=="__main__":unittest.main()
