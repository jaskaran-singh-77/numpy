import pandas as pd
import ast

# ── Live log analysis ──────────────────────────────────────────────
df = pd.read_csv('gesture_project/prediction_log.csv')
print('Total predictions:', len(df))
labeled = df[df['expected'].notna()].copy()
print(f'Labeled attempts: {len(labeled)}')
print()

print('=== Per-letter confusion (expected -> top predicted) ===')
for letter in sorted(labeled['expected'].unique()):
    sub = labeled[labeled['expected'] == letter]
    correct = (sub['predicted'] == letter).sum()
    top = sub['predicted'].value_counts().head(3)
    print(f'  {letter:2s} ({len(sub):3d} attempts, {correct:3d} correct): {dict(top)}')

print()
print('=== Live landmark ranges (first 5 rows) ===')
for i, row in df.head(5).iterrows():
    try:
        lm = ast.literal_eval(str(row['landmarks']))
        nonzero = [v for v in lm if v != 0]
        print(f'  row {i}: len={len(lm)}, min={min(lm):.4f}, max={max(lm):.4f}, nonzero={len(nonzero)}')
    except Exception as e:
        print(f'  row {i}: parse error - {e}')

print()

# ── Training data ranges ───────────────────────────────────────────
print('=== Training landmark ranges (first 5 rows) ===')
df2 = pd.read_csv('gesture_project/isl_landmarks.csv')
for i in range(5):
    lm = ast.literal_eval(df2.iloc[i]['data'])
    nonzero = [v for v in lm if v != 0]
    label = df2.iloc[i]['label']
    print(f'  row {i} (label={label}): len={len(lm)}, min={min(lm):.4f}, max={max(lm):.4f}, nonzero={len(nonzero)}')

print()

# ── How many live rows have zeros in first 63 vs last 63 slots ────
print('=== Hand slot usage in live data (which hand is being detected?) ===')
left_only = 0
right_only = 0
both = 0
for i, row in df.iterrows():
    try:
        lm = ast.literal_eval(str(row['landmarks']))
        first_half = lm[:63]
        second_half = lm[63:]
        has_left = any(v != 0 for v in first_half)
        has_right = any(v != 0 for v in second_half)
        if has_left and has_right:
            both += 1
        elif has_left:
            left_only += 1
        else:
            right_only += 1
    except:
        pass

print(f'  Both hands : {both}')
print(f'  Left only  : {left_only}')
print(f'  Right only : {right_only}')

print()

# ── Same breakdown for training data ──────────────────────────────
print('=== Hand slot usage in training data ===')
left_only = 0
right_only = 0
both = 0
for i in range(len(df2)):
    lm = ast.literal_eval(df2.iloc[i]['data'])
    first_half = lm[:63]
    second_half = lm[63:]
    has_left = any(v != 0 for v in first_half)
    has_right = any(v != 0 for v in second_half)
    if has_left and has_right:
        both += 1
    elif has_left:
        left_only += 1
    else:
        right_only += 1

print(f'  Both hands : {both}')
print(f'  Left only  : {left_only}')
print(f'  Right only : {right_only}')
