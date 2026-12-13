with open('/tmp/opencode/Spl/spl.md', 'r') as f:
    content = f.read()

old = '''| accum bytes AS total_bytes
| accum count AS event_number

---

### 4.2.5 Centralized Streaming Commands 🟡

#### `sort` 🟡
```'''

new = '''| accum bytes AS total_bytes
| accum count AS event_number

---

#### `makemv` 🟢
```
🟢 DIST-STREAM
```
**Purpose**: Convert a delimited string into a multivalue field  
**Why**: Convert comma-separated or delimiter-separated values into a multivalue field for further processing with `mvexpand`, `mvfilter`, etc.  
**Skepticism**: Creates multivalue fields which can explode event count when followed by `mvexpand`. Use with care.
```spl
| eval tags = "web,prod,critical"
| makemv delim="," tags
```

---

#### `multikv` 🟢
```
🟢 DIST-STREAM
```
**Purpose**: Extract key-value pairs from tabular data  
**Why**: Extract structured key-value pairs from unstructured tabular data (e.g., CSV-like output, command output)  
**Skepticism**: Can be expensive on large datasets. Use targeted field extraction when possible.
```spl
| multikv
```

---

#### `multisearch` 🟢
```
🟢 DIST-STREAM
```
**Purpose**: Run multiple searches in parallel and combine results  
**Why**: Run multiple independent searches against the same data and combine results into a single output  
**Skepticism**: Resource-intensive — runs multiple searches concurrently. Can overwhelm search head on complex subsearches.
```spl
| multisearch
  [ search index=windows EventCode=4625 | stats count AS fails BY user ]
  [ search index=windows EventCode=4624 | stats count AS successes BY user ]
```

---

#### `timewrap` 🟢
```
🟢 DIST-STREAM
```
**Purpose**: Compare values across time periods  
**Why**: Compare current period metrics with previous period (e.g., this week vs last week) for anomaly detection  
**Skepticism**: Requires aligned time buckets. Works best with `timechart` output.
```spl
| timechart span=1h count BY user
| timewrap 1h
```

---

### 4.2.5 Centralized Streaming Commands 🟡

#### `sort` 🟡'''

if old in content:
    content = content.replace(old, new)
    with open('/tmp/opencode/Spl/spl.md', 'w') as f:
        f.write(content)
    print('Success!')
else:
    print('Not found!')
    idx = content.find('| accum bytes AS total_bytes')
    if idx >= 0:
        print(repr(content[idx:idx+300]))