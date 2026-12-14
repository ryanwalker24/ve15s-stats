"""Build the site: python3 build_site.py season.json out.html [--analytics CODE]
--analytics adds the GoatCounter visitor counter (used for the GitHub Pages copy only)."""
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[1:]
code = None
if "--analytics" in args:
    i = args.index("--analytics"); code = args[i + 1]; del args[i:i + 2]
data = open(args[0]).read().replace("</", "<\\/")
html = open(os.path.join(here, "template.html")).read().replace("__DATA__", data)
if code:
    gc = ('<script>window.goatcounter={path:function(){return location.pathname+(location.hash||"#team")}};'
          'window.addEventListener("hashchange",function(){if(window.goatcounter.count)window.goatcounter.count({path:location.pathname+location.hash})});</script>\n'
          f'<script data-goatcounter="https://{code}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>\n')
    html = html.replace("</body>", gc + "</body>", 1)
open(args[1], "w").write(html)
print("wrote", args[1], len(html), "bytes", "(with visitor counter)" if code else "")
