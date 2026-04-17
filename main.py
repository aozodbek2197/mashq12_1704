# 1-mashq
a = {"x": 1}
b = {"y": 2}
print({**a, **b})
# 2-mashq
nums = [1, 2, 2, 3]
print({x for x in nums if nums.count(x) == 1})
# 3-mashq
nums = [1, 2, 3]
res = []
s = 0

for n in nums:
    s += n
    res.append(s)

print(res)
# 4-mashq
pairs = [("a", 1), ("a", 2), ("b", 3)]
d = {}

for k, v in pairs:
    d.setdefault(k, []).append(v)

print(d)
# 5-mashq
matrix = [[1, 2], [3, 4]]
print(list(zip(*matrix)))
