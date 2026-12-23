# batatui

A [Blood](https://github.com/anomalyco/blood) library for cooking up terminal user interfaces.

> [!NOTE]
> Batatui is an experimental port of [Ratatui](https://github.com/ratatui/ratatui) from Rust to Blood.
> We’re keeping the two implementations close so we can test them side by side.
> If Blood’s verification tools uncover a bug or a benchmark suggests a speedup, we’ll check whether the same fix helps Ratatui.

![Batatui’s bat mascot and demo2 tabs for recipes, email, traceroute and weather](examples/demo2.gif)

## Try it

Run from the project root with Blood 0.0.19 and a UTF-8 terminal.

```sh
blood run             # 17 widget examples
blood run -- apps     # 32 apps
blood run -- app demo2
```

**Tab** switches galleries, **↑/↓** selects, **Enter** opens and **Esc** goes back.

## Use it in your own Blood package

Put this package and your application in the same Blood workspace. For
example, a workspace with sibling directories `app/` and `batatui/`
can use the following files. The dependency declares `allow_ffi` for the
standard library's POSIX terminal polling calls.

`workspace.blood`

```blood
Workspace { members: ["app", "batatui"] }
```

`app/package.blood`

```blood
Package {
    name: "app"
    entry: "app.main"
    deps: [Dep { name: "batatui", allow_ffi: true }]
}
```

`app/main.blood`

```blood
namespace app
pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let area = batatui.rect(0,0,15,3)
    let f = batatui.Terminal {}.frame(area)
    let w = batatui.Bordered {
        block: batatui.Block { title: "Test" }
        content: "Hello"
    }
    f.render_widget(w,area)
    std.sys.Stdio.write_out(f.buffer.plain())?
}
```

Run `blood run app.main` from the workspace root. The external package test
in [tools/consumer_test.sh](tools/consumer_test.sh) exercises this API.

```text
┌Test─────────┐
│Hello        │
└─────────────┘
```

## More demos

Run any example with `blood run -- app <name>`. Each name links to its [VHS tape](examples/vhs).

| Dashboards and charts | Interactive widgets |
| :---: | :---: |
| ![Dashboard cycling through live charts, server routes and colors](examples/demo.gif)<br>[`demo`](examples/vhs/demo.tape) | ![Moving between contacts and changing the table palette](examples/table.gif)<br>[`table`](examples/vhs/table.tape) |
| ![Rotating a 3D volatility surface and switching palettes](examples/volatility-surface.gif)<br>[`volatility-surface`](examples/vhs/volatility-surface.tape) | ![Editing constraints and spacing across seven layouts](examples/constraint-explorer.gif)<br>[`constraint-explorer`](examples/vhs/constraint-explorer.tape) |
| ![Live signals alongside bar, line and scatter charts](examples/chart.gif)<br>[`chart`](examples/vhs/chart.tape) | ![Four progress gauges comparing percentages, ratios and Unicode](examples/gauge.gif)<br>[`gauge`](examples/vhs/gauge.tape) |

[App controls](APPS.md) · [Library guide](CONTRIBUTING.md#library-guide) · [Contributing](CONTRIBUTING.md) · [MIT license](LICENSE)
