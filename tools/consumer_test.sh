#!/bin/sh
# Build the public API from a package outside this source tree.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cd "$d"
mkdir app
mkdir rat; cp "$root"/*.blood rat/
echo 'Workspace { members: ["app","rat"] }' > workspace.blood
echo 'Package { name: "app", entry: "app.main", deps: [Dep { name: "bloody_ratatui", allow_ffi: true }] }' > app/package.blood
cat > app/main.blood <<'BLOOD'
namespace app
pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let area = bloody_ratatui.rect(0,0,15,3)
    let f = bloody_ratatui.Terminal {}.frame(area)
    let w = bloody_ratatui.Bordered { block: bloody_ratatui.Block { title: "Test" }, content: "Hello" }
    f.render_widget(w,area)
    std.sys.Stdio.write_out(f.buffer.plain())?
}
BLOOD
blood run app.main > actual
cat > expected <<'FRAME'
┌Test─────────┐
│Hello        │
└─────────────┘
FRAME
diff -u expected actual
echo 'External Blood package passed'
