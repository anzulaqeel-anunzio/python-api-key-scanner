# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import re
import os

class ApiKeyScanner:
    # More specific patterns than project 172
    PATTERNS = {
        'Stripe Test Key': re.compile(r'sk_test_[0-9a-zA-Z]{24}'),
        'Stripe Live Key': re.compile(r'sk_live_[0-9a-zA-Z]{24}'),
        'Google API Key': re.compile(r'AIza[0-9A-Za-z\-_]{35}'),
        'Slack Token': re.compile(r'xox[baprs]-([0-9a-zA-Z]{10,48})'),
        'GitHub Token': re.compile(r'gh[pousr]_[A-Za-z0-9_]{36,255}'),
        # Generic "Bearer" token high entropy? Hard to distinguish from random strings.
    }

    @staticmethod
    def is_likely_test(line):
        if 'test' in line.lower() or 'example' in line.lower():
            return True
        return False

    @staticmethod
    def scan_file(filepath):
        issues = []
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                
            for line_num, line in enumerate(content.splitlines(), 1):
                for name, pattern in ApiKeyScanner.PATTERNS.items():
                    matches = pattern.findall(line)
                    for match in matches:
                        # Skip if it looks like a test/example context?
                        # Using loose heuristic
                        
                        issues.append({
                            'line': line_num,
                            'file': filepath,
                            'type': name,
                            'match': match[:6] + '...' + match[-4:], # Mask result
                            'msg': f"{name} detected"
                        })
        except Exception:
            pass
        return issues

    @staticmethod
    def scan_directory(directory):
        all_issues = []
        for root, dirs, files in os.walk(directory):
            if 'node_modules' in dirs: dirs.remove('node_modules')
            if '.git' in dirs: dirs.remove('.git')
            
            for file in files:
                # Scan code files and config
                if file.endswith(('.py', '.js', '.ts', '.env', '.json', '.xml', '.yml', '.yaml', '.php')):
                    path = os.path.join(root, file)
                    issues = ApiKeyScanner.scan_file(path)
                    all_issues.extend(issues)
        return all_issues

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
