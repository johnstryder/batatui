# Build with blood build, then run vhs examples/vhs/demo2.tape from the repo root.
Output "examples/demo2.gif"
Set Shell "bash"
Set Theme {"background":"#14090e","foreground":"#ffeee2","cursor":"#ff6375"}
Set FontFamily "DejaVu Sans Mono"
Set FontSize 22
Set Width 1160
Set Height 480
Set Padding 0
Set Framerate 10
Hide
Type@1ms "./batatui app demo2"
Enter
Sleep 1s
Show

# About
Sleep 200ms
Screenshot "examples/vhs/demo2-about.png"
Sleep 2s
Down
Sleep 500ms
Down
Sleep 800ms

# Recipe
Tab
Sleep 400ms
Screenshot "examples/vhs/demo2-recipe.png"
Sleep 800ms
Down@350ms 7
Sleep 800ms

# Email
Tab
Sleep 400ms
Screenshot "examples/vhs/demo2-email.png"
Sleep 700ms
Down@500ms 4
Sleep 1s

# Traceroute
Tab
Sleep 400ms
Screenshot "examples/vhs/demo2-trace.png"
Sleep 500ms
Down@200ms 10
Sleep 1s

# Weather
Tab
Sleep 400ms
Screenshot "examples/vhs/demo2-weather.png"
Down@100ms 34
Sleep 2s
Hide
Type "q"
