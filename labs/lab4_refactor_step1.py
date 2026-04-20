# ===== Step 1 — Identify All Violations =====

# MESSY CODE — add violation comments only, no fixes yet

#Magic Numbers: no named constants
def calc(x,y,z,t):  # VIOLATION: no spaces after commas, names like 'calc' and x,y,z,t are meaningless does not describe their role
    r = 0
    if t == 1:
        r = x * y * 0.1  # VIOLATION: magic number 0.1
    elif t==2:  # VIOLATION: no spaces around == operator
        if x > 5000:  # VIOLATION: magic number 5000
            r = x *y*0.08  # VIOLATION: magic numbers 0.8, no spaces around *
        else:
            r = (x*y)*0.12  # VIOLATION: no space around =; magic number 0.12
    elif t == 3:
        r = x * y   
        if z > 100:  # VIOLATION: magic number 100
            r = r * 0.95  # VIOLATION: magic number 0.95
        if z > 500:  # VIOLATION: magic number 500, should be elif
            r = r * 0.9  # VIOLATION: magic number 0.9
    return r



# VIOLATION: variable names i, res, p, t, r are all single-letter
# VIOLATION: function does multiple things: filters, calculates, and sums
def proc(items, d):  # VIOLATION: no spaces after comma, names 'proc' and 'd' are meaningless
    res = []
    for i in items:
        if i["qty"] > 0:
            p = calc(i["price"], i["qty"], d, i["type"])
            res.append({"item": i["name"], "total": p})
    if len(res) > 0:  # VIOLATION: use 'if res' instead — more Pythonic
        t = 0
        for r in res:  # VIOLATION: 't' shadows built-in sum pattern; 'r' is cryptic
            t = t + r["total"]
        return res, t
    else:
        return [], 0
