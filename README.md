# Exposed API Key Pattern Scanner

A specialized security tool that hunts for well-known API key formats (Stripe, Google, Slack, GitHub) inadvertently left in your source code.

<!-- Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742 -->

## Features

*   **Vendor Specific**: Detects patterns for major services:
    *   Stripe (Live/Test)
    *   Google Cloud / Firebase
    *   Slack
    *   GitHub Tokens
*   **Safety First**: Masks output tokens to prevent leaking them in logs.
*   **Zero Dependencies**: Pure Python.

## Usage

```bash
python run_scanner.py [path]
```

### Examples

**1. Scan Project**
```bash
python run_scanner.py src/
```

**2. Detects**
```python
stripe_key = "sk_live_..." # Flagged immediately
```

## Requirements

*   Python 3.x

## Contributing

Developed for Anunzio International by Anzul Aqeel.
Contact: +971545822608 or +971585515742

## License

MIT License. See [LICENSE](LICENSE) for details.


---
### 🔗 Part of the "Ultimate Utility Toolkit"
This tool is part of the **[Anunzio International Utility Toolkit](https://github.com/anzulaqeel-anunzio/ultimate-utility-toolkit)**.
Check out the full collection of **180+ developer tools, scripts, and templates** in the master repository.

Developed for Anunzio International by Anzul Aqeel.
