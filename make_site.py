"""Generate the release artifact after tests pass."""
import sys
from decimal import Decimal
from html import escape
from pathlib import Path

from cart import total, total_with_discount

try:
    amount = total(500, 2)
    original = Decimal(2500) * 3
    discounted = total_with_discount(2500, 3)
    original_text = escape(f"\u20b9{original:.2f}")
    discounted_text = escape(f"\u20b9{discounted:.2f}")
except Exception as exc:
    print(f"Error generating site: {exc}", file=sys.stderr)
    sys.exit(1)

page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Shopping Demo</title></head>
<body style="font-family:Arial,sans-serif;max-width:600px;margin:3em auto">
<h1>Shopping Cart Demo</h1>
<p>Two items at 500 each: <strong>{escape(str(amount))}</strong></p>
<p>Bulk discount example: <strong>{original_text}</strong> becomes <strong>{discounted_text}</strong></p>
<p>This is the generated artifact from AWS CodeBuild.</p>
</body></html>
'''
Path('dist').mkdir(exist_ok=True)
Path('dist/index.html').write_text(page, encoding='utf-8')
print('Generated dist/index.html')
