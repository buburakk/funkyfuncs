from functools import cache, lru_cache


def _to_expression(text, slashes):
    return {"text": text, "slashes": slashes}


def _to_literal(arr, i):
    return _to_expression(str(arr[i]), 0)


def _to_concatenate(left, right):
    return _to_expression(f"{left["text"]} / {right["text"]}",
                          left["slashes"] + right["slashes"] + 1)


def _is_repetition(arr, i, j, block_size):
    block = arr[i:i + block_size]
    for k in range(i, j + 1, block_size):
        if arr[k:k + block_size] != block:
            return False
    return True


def _is_symmetric(arr, i, j):
    length = j - i + 1
    if length % 2 != 0:
        return False
    half = length // 2
    return arr[i:i + half] == arr[i + half:j + 1][::-1]


def array_compression_v1(arr):
    """This function converts a laminate stacking sequence into a compact LaTeX-ready representation
    (laminate code), version 1, by identifying consecutive repetitions, repeated angle patterns, and mirror-symmetric
    patterns in the sequence. The notation uses square brackets to enclose the full
    laminate, forward slashes to separate angles or patterns, numeric subscripts to denote the number
    of consecutive repetitions, and a capital subscript 'S' to denote mirror symmetry. Single
    occurrences are written without subscripts, while repeated multi-angle patterns are
    enclosed in parentheses.

    Examples:

        [15, 15, 15, 15]   --->   [15_{4}]
        [90, 0, 90, 0]   --->   [(90 / 0)_{2}]
        [45, 30, 30, 45]   --->   [(45 / 30)_{S}]
        [45, 90, 0, 90, 0, 0]   --->   [45 / (90 / 0)_{2} / 0]
        [45, 45, 45, 30, 30, 30, 30, 45, 45, 45]   --->   [(45_{3} / 30_{2})_{S}]

    :param arr: List of fiber orientation angles representing the laminate stacking sequence
    :type arr: list
    :return: Simplified laminate notation string suitable for direct use in LaTeX documents
    :rtype: str
    """

    n = len(arr)
    dp = [[None for _ in range(n)] for _ in range(n)]
    for length in range(1, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if i == j:
                dp[i][j] = _to_literal(arr, i)
                continue
            candidates = []
            for k in range(i, j):
                candidates.append(_to_concatenate(dp[i][k], dp[k + 1][j]))
            segment_size = j - i + 1
            repetition_found = False
            for block_size in range(1, segment_size // 2 + 1):
                if segment_size % block_size != 0:
                    continue
                if _is_repetition(arr, i, j, block_size):
                    base = dp[i][i + block_size - 1]
                    count = segment_size // block_size
                    if base["slashes"] == 0:
                        text = f"{base["text"]}_{{{str(count)}}}"
                    else:
                        text = f"({base["text"]})_{{{str(count)}}}"
                    candidates.append(_to_expression(text, base["slashes"]))
                    repetition_found = True
                    break
            if not repetition_found and _is_symmetric(arr, i, j):
                half = segment_size // 2
                base = dp[i][i + half - 1]
                if base["slashes"] == 0:
                    text = f"{base["text"]}_{{S}}"
                else:
                    text = f"({base["text"]})_{{S}}"
                candidates.append(_to_expression(text, base["slashes"]))
            dp[i][j] = min(candidates, key=lambda e: (e["slashes"], len(e["text"])))
    return f"[{dp[0][n - 1]["text"]}]"


@cache
def _solve_two(arr, i, j):
    if i == j:
        return _to_literal(arr, i)
    candidates = []
    for k in range(i, j):
        left = _solve_two(arr, i, k)
        right = _solve_two(arr, k + 1, j)
        candidates.append(_to_concatenate(left, right))
    segment_size = j - i + 1
    repetition_found = False
    for block_size in range(1, segment_size // 2 + 1):
        if segment_size % block_size != 0:
            continue
        if _is_repetition(arr, i, j, block_size):
            base = _solve_two(arr, i, i + block_size - 1)
            count = segment_size // block_size
            if base["slashes"] == 0:
                text = f"{base["text"]}_{{{count}}}"
            else:
                text = f"({base["text"]})_{{{count}}}"
            candidates.append(_to_expression(text, base["slashes"]))
            repetition_found = True
            break
    if not repetition_found and _is_symmetric(arr, i, j):
        half = segment_size // 2
        base = _solve_two(arr, i, i + half - 1)
        if base["slashes"] == 0:
            text = f"{base["text"]}_{{S}}"
        else:
            text = f"({base["text"]})_{{S}}"
        candidates.append(_to_expression(text, base["slashes"]))
    return min(candidates, key=lambda e: (e["slashes"], len(e["text"])))


def array_compression_v2(arr):
    """This function converts a laminate stacking sequence into a compact LaTeX-ready representation
    (laminate code), version 2, by identifying consecutive repetitions, repeated angle patterns, and mirror-symmetric
    patterns in the sequence. The notation uses square brackets to enclose the full
    laminate, forward slashes to separate angles or patterns, numeric subscripts to denote the number
    of consecutive repetitions, and a capital subscript 'S' to denote mirror symmetry. Single
    occurrences are written without subscripts, while repeated multi-angle patterns are
    enclosed in parentheses.

    Examples:

        [15, 15, 15, 15]   --->   [15_{4}]
        [90, 0, 90, 0]   --->   [(90 / 0)_{2}]
        [45, 30, 30, 45]   --->   [(45 / 30)_{S}]
        [45, 90, 0, 90, 0, 0]   --->   [45 / (90 / 0)_{2} / 0]
        [45, 45, 45, 30, 30, 30, 30, 45, 45, 45]   --->   [(45_{3} / 30_{2})_{S}]

    :param arr: List of fiber orientation angles representing the laminate stacking sequence
    :type arr: list
    :return: Simplified laminate notation string suitable for direct use in LaTeX documents
    :rtype: str
    """

    n = len(arr)
    arr = tuple(arr)
    return f"[{_solve_two(arr, 0, n - 1)["text"]}]"


@lru_cache(None)
def _solve_three(arr, i, j):
    if i == j:
        return _to_literal(arr, i)
    candidates = []
    for k in range(i, j):
        left = _solve_three(arr, i, k)
        right = _solve_three(arr, k + 1, j)
        candidates.append(_to_concatenate(left, right))
    segment_size = j - i + 1
    repetition_found = False
    for block_size in range(1, segment_size // 2 + 1):
        if segment_size % block_size != 0:
            continue
        if _is_repetition(arr, i, j, block_size):
            base = _solve_three(arr, i, i + block_size - 1)
            count = segment_size // block_size
            if base["slashes"] == 0:
                text = f"{base["text"]}_{{{count}}}"
            else:
                text = f"({base["text"]})_{{{count}}}"
            candidates.append(_to_expression(text, base["slashes"]))
            repetition_found = True
            break
    if not repetition_found and _is_symmetric(arr, i, j):
        half = segment_size // 2
        base = _solve_three(arr, i, i + half - 1)
        if base["slashes"] == 0:
            text = f"{base["text"]}_{{S}}"
        else:
            text = f"({base["text"]})_{{S}}"
        candidates.append(_to_expression(text, base["slashes"]))
    return min(candidates, key=lambda e: (e["slashes"], len(e["text"])))


def array_compression_v3(arr):
    """This function converts a laminate stacking sequence into a compact LaTeX-ready representation
    (laminate code), version 3, by identifying consecutive repetitions, repeated angle patterns, and mirror-symmetric
    patterns in the sequence. The notation uses square brackets to enclose the full
    laminate, forward slashes to separate angles or patterns, numeric subscripts to denote the number
    of consecutive repetitions, and a capital subscript 'S' to denote mirror symmetry. Single
    occurrences are written without subscripts, while repeated multi-angle patterns are
    enclosed in parentheses.

    Examples:

        [15, 15, 15, 15]   --->   [15_{4}]
        [90, 0, 90, 0]   --->   [(90 / 0)_{2}]
        [45, 30, 30, 45]   --->   [(45 / 30)_{S}]
        [45, 90, 0, 90, 0, 0]   --->   [45 / (90 / 0)_{2} / 0]
        [45, 45, 45, 30, 30, 30, 30, 45, 45, 45]   --->   [(45_{3} / 30_{2})_{S}]

    :param arr: List of fiber orientation angles representing the laminate stacking sequence
    :type arr: list
    :return: Simplified laminate notation string suitable for direct use in LaTeX documents
    :rtype: str
    """

    n = len(arr)
    arr = tuple(arr)
    return f"[{_solve_three(arr, 0, n - 1)["text"]}]"


def _literal(arr, i):
    return {
        "kind": "literal",
        "array": [arr[i]],
        "children": [],
        "count": 0,
        "slashes": 0
    }


def _concatenate(left, right):
    return {
        "kind": "concat",
        "array": left["array"] + right["array"],
        "children": [left, right],
        "count": 0,
        "slashes": left["slashes"] + right["slashes"] + 1
    }


def _repeat(base, count):
    return {
        "kind": "repeat",
        "array": base["array"] * count,
        "children": [base],
        "count": count,
        "slashes": base["slashes"]
    }


def _symmetric(base):
    return {
        "kind": "symmetric",
        "array": base["array"] + base["array"][::-1],
        "children": [base],
        "count": 0,
        "slashes": base["slashes"]
    }


def _expression_to_string(expr):
    kind = expr["kind"]
    if kind == "literal":
        return str(expr["array"][0])
    if kind == "concat":
        left, right = expr["children"]
        return f"{_expression_to_string(left)} / {_expression_to_string(right)}"
    if kind == "repeat":
        base = expr["children"][0]
        base_str = _expression_to_string(base)
        if base["slashes"] > 0:
            base_str = f"({base_str})"
        return f"{base_str}_{{{str(expr["count"])}}}"
    if kind == "symmetric":
        base = expr["children"][0]
        base_str = _expression_to_string(base)
        if base["slashes"] > 0:
            base_str = f"({base_str})"
        return f"{base_str}_{{S}}"
    raise ValueError("Unknown expression type!")


def array_compression_v4(arr):
    """This function converts a laminate stacking sequence into a compact LaTeX-ready representation
    (laminate code), version 4, by identifying consecutive repetitions, repeated angle patterns, and mirror-symmetric
    patterns in the sequence. The notation uses square brackets to enclose the full
    laminate, forward slashes to separate angles or patterns, numeric subscripts to denote the number
    of consecutive repetitions, and a capital subscript 'S' to denote mirror symmetry. Single
    occurrences are written without subscripts, while repeated multi-angle patterns are
    enclosed in parentheses.

    Examples:

        [15, 15, 15, 15]   --->   [15_{4}]
        [90, 0, 90, 0]   --->   [(90 / 0)_{2}]
        [45, 30, 30, 45]   --->   [(45 / 30)_{S}]
        [45, 90, 0, 90, 0, 0]   --->   [45 / (90 / 0)_{2} / 0]
        [45, 45, 45, 30, 30, 30, 30, 45, 45, 45]   --->   [(45_{3} / 30_{2})_{S}]

    :param arr: List of fiber orientation angles representing the laminate stacking sequence
    :type arr: list
    :return: Simplified laminate notation string suitable for direct use in LaTeX documents
    :rtype: str
    """

    n = len(arr)
    dp = [[None for _ in range(n)] for _ in range(n)]
    for length in range(1, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if i == j:
                dp[i][j] = _literal(arr, i)
                continue
            candidates = []
            for k in range(i, j):
                candidates.append(_concatenate(dp[i][k], dp[k + 1][j]))
            segment_size = j - i + 1
            repetition_found = False
            for block_size in range(1, segment_size // 2 + 1):
                if segment_size % block_size != 0:
                    continue
                if _is_repetition(arr, i, j, block_size):
                    base = dp[i][i + block_size - 1]
                    count = segment_size // block_size
                    candidates.append(_repeat(base, count))
                    repetition_found = True
                    break
            if not repetition_found and _is_symmetric(arr, i, j):
                half = segment_size // 2
                base = dp[i][i + half - 1]
                candidates.append(_symmetric(base))
            dp[i][j] = min(candidates, key=lambda e: (e["slashes"], len(e["array"])))
    return f"[{_expression_to_string(dp[0][n - 1])}]"
