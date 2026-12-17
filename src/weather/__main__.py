from interpreter import display
from views import Image, Text, VStack

from weather.widget import widget

# The card the widget shows, here in the app.
content = widget()
display(
    VStack(
        Image.system(content.symbol).font('large_title'),
        Text(content.title).font('large_title'),
        *(Text(line).font('subheadline') for line in content.lines),
        spacing=4,
    ).padding().foreground('white').background(content.color)
)
