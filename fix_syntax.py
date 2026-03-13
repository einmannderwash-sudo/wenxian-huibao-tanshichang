with open('/Users/econ_cyl/Desktop/碳市场/汇报_碳市场建设与企业要素错配.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Replace literal backslash-backtick with backtick
text = text.replace('\\`', '`')

# Replace literal backslash-dollar with dollar
text = text.replace('\\$', '$')

with open('/Users/econ_cyl/Desktop/碳市场/汇报_碳市场建设与企业要素错配.html', 'w', encoding='utf-8') as f:
    f.write(text)
