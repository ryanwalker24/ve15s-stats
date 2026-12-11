"""Build the site: python3 build_site.py season.json out.html"""
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
data = open(sys.argv[1]).read().replace("</", "<\\/")
html = open(os.path.join(here, "template.html")).read().replace("__DATA__", data)
open(sys.argv[2], "w").write(html)
print("wrote", sys.argv[2], len(html), "bytes")
