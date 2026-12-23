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

[App controls](APPS.md) · [Use the library](CONTRIBUTING.md#use-it-in-your-own-blood-package) · [Contributing](CONTRIBUTING.md) · [MIT license](LICENSE)
