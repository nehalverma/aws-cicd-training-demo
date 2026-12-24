"""Generate the release artifact after tests pass."""
from pathlib import Path
from html import escape
from cart import total

amount = total(500, 2)
page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Shopping Demo</title></head>
<body style="font-family:Arial,sans-serif;max-width:600px;margin:3em auto">
<h1>Shopping Cart Demo</h1>
<p>Two items at 500 each: <strong>{escape(str(amount))}</strong></p>
<p>This is the generated artifact from AWS CodeBuild.</p>
</body></html>
'''
Path('dist').mkdir(exist_ok=True)
Path('dist/index.html').write_text(page, encoding='utf-8')
print('Generated dist/index.html')
