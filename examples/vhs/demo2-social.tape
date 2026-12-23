# Build with blood build, then run vhs examples/vhs/demo2-social.tape from the repo root.
Output "examples/vhs/demo2-social.gif"
Set Shell "bash"
Set Theme {"background":"#14090e","foreground":"#ffeee2","cursor":"#ff6375"}
Set FontFamily "DejaVu Sans Mono"
Set FontSize 22
Set Width 1280
Set Height 640
Set Padding 60
Set Framerate 10
Hide
Type@1ms "./batatui app demo2"
Enter
Sleep 1s
Show

# About
Sleep 200ms
Sleep 2s
Down
Sleep 500ms
Down
Sleep 800ms

# Recipe
Tab
Sleep 400ms
Sleep 800ms
Down@350ms 7
Sleep 800ms

# Email
Tab
Sleep 400ms
Sleep 700ms
Down@500ms 4
Sleep 1s

# Traceroute
Tab
Sleep 400ms
Sleep 500ms
Down@200ms 10
Sleep 1s

# Weather
Tab
Sleep 400ms
Down@100ms 34
Sleep 2s
Hide
Type "q"
