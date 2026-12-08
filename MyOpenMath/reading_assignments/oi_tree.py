# Fill-in tree diagrams in the style of Exercise 3.19 (HTML table with branch lines as cell borders),
# generalized to k primary branches with 2 secondary branches each, plus a showasciisvg drawing.
def tree_parts(s, var1, var2, prim, sec, p, cond, digits=4, tol=0.0001, jtol=None):
    """s: first AB index. prim: k labels; sec: 2 labels; p: k primary probs; cond: k pairs of conditional probs.
    Returns (control_code, html_table, solution_html, next_index, anstypes_list)."""
    k = len(prim); jtol = jtol or tol
    iv1, iv2 = s, s+1
    ip = [s+2+i for i in range(k)]
    ic = [[s+2+k+2*i, s+3+k+2*i] for i in range(k)]
    ij = [[s+2+3*k+2*i, s+3+3*k+2*i] for i in range(k)]
    nxt = s+2+5*k
    c = f'$tvars = array("{var1}","{var2}")\n'
    for i in (iv1, iv2):
        c += f'$questions[{i}] = $tvars\n$displayformat[{i}] = "select"\n$noshuffle[{i}] = "all"\n'
    c += f"$answer[{iv1}] = 0\n$answer[{iv2}] = 1\n"
    for i in range(k):
        c += f'$tp{i} = {p[i]}\n$answer[{ip[i]}] = $tp{i}\n$abstolerance[{ip[i]}] = {tol}\n$showanswer[{ip[i]}] = "{p[i]}"\n'
        for j in range(2):
            c += f'$tc{i}{j} = {cond[i][j]}\n$answer[{ic[i][j]}] = $tc{i}{j}\n$abstolerance[{ic[i][j]}] = {tol}\n$showanswer[{ic[i][j]}] = "{cond[i][j]}"\n'
            c += f'$tj{i}{j} = $tp{i}*$tc{i}{j}\n$dtj{i}{j} = prettyreal($tj{i}{j},{digits},"")\n'
            c += f'$answer[{ij[i][j]}] = $tj{i}{j}\n$abstolerance[{ij[i][j]}] = {jtol}\n$showanswer[{ij[i][j]}] = "{p[i]} &times; {cond[i][j]} = $dtj{i}{j}"\n'
    # drawing
    H = 28*k + 10; top0 = 28*k + 4
    py = [top0 - 28*i - 0.45*28 for i in range(k)]
    ly = [[top0 - 28*i - 0.15*28, top0 - 28*i - 0.75*28] for i in range(k)]
    ry = sum(py)/k
    d = f"$tree = 'initPicture(0,100,0,{H});'\n"
    d += "$tree .= '" + "".join(f"line([3,{ry:.1f}],[30,{py[i]:.1f}]);" for i in range(k)) + "'\n"
    d += "$tree .= '" + "".join(f"line([31,{py[i]:.1f}],[58,{ly[i][j]:.1f}]);" for i in range(k) for j in range(2)) + "'\n"
    d += f"$tree .= 'text([15,{H-3}],\"{var1}\");text([45,{H-3}],\"{var2}\");'\n"
    for i in range(k):
        d += f"$tree .= 'text([15,{(ry+py[i])/2:.1f}],\"{prim[i]}, {p[i]}\",\"{'above' if py[i]>=ry else 'below'}\");'\n"
        for j in range(2):
            d += f"$tree .= 'text([42,{(py[i]+ly[i][j])/2:.1f}],\"{sec[j]}, {cond[i][j]}\",\"{'above' if j==0 else 'below'}\");'\n"
            d += f"$tree .= 'text([59,{ly[i][j]:.1f}],\"' . \"{p[i]} * {cond[i][j]} = $dtj{i}{j}\" . '\",\"right\");'\n"
    alt = f"Tree diagram. First branch, {var1}: " + "; ".join(f"{prim[i]} {p[i]}" for i in range(k)) + f". Second branch, {var2}: " + "; ".join(
        f"after {prim[i]}, {sec[0]} {cond[i][0]} (joint $dtj{i}0) and {sec[1]} {cond[i][1]} (joint $dtj{i}1)" for i in range(k)) + "."
    d += f'$treealt = "{alt}"\n$tree = showasciisvg($tree,560,{int(330*H/66)},$treealt)\n'
    c += d
    # HTML fill-in table
    st = "padding:0 6px 2px 6px; height:30px; white-space:nowrap; vertical-align:bottom;"
    BL, BB = " border-left:2px solid #333;", " border-bottom:2px solid #333;"
    nrows = 4*k; prow = [4*i+1 for i in range(k)]; stub = round((prow[0]+prow[-1])/2)
    h = '<table style="border-collapse:collapse; margin:0.75em 0;">\n'
    h += (f'<tr><td></td><td></td><th style="padding:0 6px 6px 6px; text-align:left; font-weight:normal;">[AB{iv1}]</th>'
          f'<th style="padding:0 6px 6px 6px; text-align:left; font-weight:normal;">[AB{iv2}]</th><th style="padding:0 6px 6px 6px; text-align:left;">Joint probability</th></tr>\n')
    for r in range(nrows):
        b, q = divmod(r, 4)
        c1 = st + " width:18px; padding:0;" + (BB if r == stub else "")
        trunk = prow[0] < r <= prow[-1]
        if q == 1: c2 = (st + BB + (BL if trunk else ""), f"{prim[b]}, [AB{ip[b]}]")
        else:      c2 = (st + (BL if trunk else ""), "")
        if q == 0:   c3 = (st + BB, f"{sec[0]}, [AB{ic[b][0]}]"); c4 = f"[AB{ij[b][0]}]"
        elif q == 1: c3 = (st + BL, ""); c4 = ""
        elif q == 2: c3 = (st + BB + BL, f"{sec[1]}, [AB{ic[b][1]}]"); c4 = f"[AB{ij[b][1]}]"
        else:        c3 = (st, ""); c4 = ""
        h += "<tr>" + (f'<td rowspan="{nrows}" style="padding:0 4px; vertical-align:middle;">&#9679;</td>' if r == 0 else "")
        h += f'<td style="{c1}"></td><td style="{c2[0]}">{c2[1]}</td><td style="{c3[0]}">{c3[1]}</td><td style="{st}">{c4}</td></tr>\n'
    h += "</table>"
    # solution table
    sol = '<p style="text-align:center;">$tree</p>\n<table style="border-collapse:collapse; margin:0.5em 0;">\n'
    sol += f'<tr><th style="text-align:left; padding:2px 10px; border-bottom:1px solid #000;">{var1}</th><th style="text-align:left; padding:2px 10px; border-bottom:1px solid #000;">{var2}</th><th style="text-align:left; padding:2px 10px; border-bottom:1px solid #000;">Joint probability</th></tr>\n'
    for i in range(k):
        for j in range(2):
            sol += f'<tr><td style="padding:2px 10px;">{prim[i]} ({p[i]})</td><td style="padding:2px 10px;">{sec[j]} ({cond[i][j]})</td><td style="padding:2px 10px;">{p[i]} &times; {cond[i][j]} = $dtj{i}{j}</td></tr>\n'
    sol += "</table>"
    types = ["choices","choices"] + ["number"]*(5*k)
    return c, h, sol, nxt, types
