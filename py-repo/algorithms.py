from array import array
from collections import Counter
from math import isqrt

import numpy as np


def collatz_steps(num):
    """Calculates the number of steps required to reach 1 using the Collatz conjecture process,
    starting from the input number. For each step, it prints the current number and step count.

    :param num: A positive integer to start the Collatz sequence
    :type num: int
    :raises ValueError: If the input number is not a positive integer
    :return: None
    :rtype: None
    """

    if num <= 0:
        raise ValueError("Only positive integers are allowed!")
    check_cond = True
    step_num = 0
    while check_cond:
        print(f"Step: {step_num}, number: {num}")
        if num == 1:
            check_cond = False
        elif num % 2 == 0:
            num //= 2
        else:
            num = 3 * num + 1
        step_num += 1


def is_palindrome(word):
    """Checks whether the given word is a palindrome. A palindrome is a word that reads the same
    forwards and backwards.

    :param word: A word to be checked
    :type word: str
    :return: True if the word is a palindrome, otherwise False
    :rtype: bool
    """

    copy_str = word[::-1]
    return word == copy_str


def is_isogram(word):
    """Checks whether the given word is an isogram. An isogram is a word in which no letter occurs
    more than once.

    :param word: A word to be checked
    :type word: str
    :return: True if the word is an isogram, otherwise False
    :rtype: bool
    """

    alphabet = "abcdefghijklmnopqrstuvwxyz"
    copy_str = word.lower()
    copy_str = copy_str.strip()
    for char in alphabet:
        if copy_str.count(char) > 1:
            return False
    return True


def is_pangram(word):
    """Checks whether the given word is a pangram. A pangram is a sentence that contains every
    letter of the alphabet at least once.

    :param word: A sentence to be checked
    :type word: str
    :return: True if the sentence is a pangram, otherwise False
    :rtype: bool
    """

    alphabet = set("abcdefghijklmnopqrstuvwxyz")
    copy_str = word.lower()
    copy_str = copy_str.strip()
    return set(copy_str) >= alphabet


def is_anagram(word_one, word_two):
    """Checks whether the two given words are anagrams. An anagram is a word formed by rearranging
    the letters of another word.

    :param word_one: The first word to be checked
    :type word_one: str
    :param word_two: The second word to be checked
    :type word_two: str
    :return: True if the words are anagrams, otherwise False
    :rtype: bool
    """

    copy_str_one = word_one.lower()
    copy_str_one = copy_str_one.strip()
    copy_str_two = word_two.lower()
    copy_str_two = copy_str_two.strip()
    arr_one = list(copy_str_one)
    arr_two = list(copy_str_two)
    return arr_one == arr_two


def is_sublist(arr_one, arr_two):
    """Determines the relationship between two lists, checking if one is a sublist, superlist, equal, or unequal to the other.

    :param arr_one: The first array/list to compare
    :type arr_one: list
    :param arr_two: The second array/list to compare
    :type arr_two: list
    :return: A string describing the relationship between the two lists ('equal', 'sublist', 'superlist', or 'unequal')
    :rtype: str
    """

    len_one = len(arr_one)
    len_two = len(arr_two)
    if len_one == len_two:
        step_num = len_two - len_one + 1
        for step in range(step_num):
            if arr_one == arr_two[step:step + len_one]:
                return f"{arr_one} and {arr_two} are equal."
        return f"{arr_one} and {arr_two} are unequal."
    elif len_one < len_two:
        step_num = len_two - len_one + 1
        for step in range(step_num):
            if arr_one == arr_two[step:step + len_one]:
                return f"{arr_one} is sublist of {arr_two}."
        return f"{arr_one} and {arr_two} are unequal."
    elif len_one > len_two:
        step_num = len_one - len_two + 1
        for step in range(step_num):
            if arr_two == arr_one[step:step + len_two]:
                return f"{arr_one} is superlist of {arr_two}."
        return f"{arr_one} and {arr_two} are unequal."


def is_perfect_num(num):
    """Classifies a number as 'Deficient', 'Perfect', or 'Abundant' based on the sum of its proper divisors
    (aliquot sum). If the aliquot sum is less than, equal to, or greater than the number, it returns the
    respective classification.

    :param num: A number to be classified
    :type num: int
    :raises ValueError: If the input number is not a positive integer
    :return: 'Deficient' if the aliquot sum is less than the number, 'Perfect' if equal, and 'Abundant' if greater
    :rtype: str
    """

    if num <= 0:
        raise ValueError("Classification is only possible for positive integers!")
    aliquot_sum = 0
    for i in range(1, num):
        if num % i == 0:
            aliquot_sum += i
    if aliquot_sum < num:
        return "Deficient"
    elif aliquot_sum == num:
        return "Perfect"
    else:
        return "Abundant"


def is_valid_isbn(isbn):
    """Checks if a given ISBN-10 number is valid by calculating its checksum. The ISBN should be 10 digits
    long, with an optional 'X' as the last digit to represent 10.

    :param isbn: An ISBN-10 string, which may contain hyphens
    :type isbn: str
    :return: True if the ISBN is valid, otherwise False
    :rtype: bool
    """

    isbn = isbn.replace('-', '')
    if len(isbn) == 10:
        d10 = isbn[-1]
        if isbn[:-1].isdigit():
            if d10 == 'X':
                check_sum = sum(int(d) * w for d, w in zip(isbn[:-1], range(10, 0, -1)))
                check_sum += 10
                if check_sum % 11 == 0:
                    return True
            elif d10.isdigit():
                check_sum = sum(int(d) * w for d, w in zip(isbn[:-1], range(10, 0, -1)))
                check_sum += int(d10)
                return check_sum % 11 == 0
            return False
        return False
    return False


def is_paired(string):
    """Checks if all opening brackets ('[', '{', '(') in the input string are correctly paired
    with their respective closing brackets (']', '}', ')').

    :param string: A string containing brackets to be checked
    :type string: str
    :return: True if all brackets are correctly paired, otherwise False
    :rtype: bool
    """

    brackets = {'[': ']', '{': '}', '(': ')'}
    stack = []
    for char in string:
        if char in brackets.keys():
            stack.append(char)
        if char in brackets.values() and ((not stack) or (brackets[stack.pop()] != char)):
            return False
    return len(stack) == 0


def is_ragged_v1(arr):
    """Determines whether a given nested array/list is ragged, i.e., whether its 
    subarrays/sublists have inconsistent dimensions, version 1. For instance, 
    for the input '[0, 1, [2, [3, 4, 5]]]', the function returns 'True'.

    :param arr: An array/list to be checked for raggedness
    :type arr: list
    :return: A boolean indicating whether the given nested array/list is ragged
    :rtype: bool
    """

    if not isinstance(arr, list):
        return False
    if not arr:
        return False
    first = arr[0]
    for item in arr[1:]:
        if isinstance(item, list) != isinstance(first, list):
            return True
    if isinstance(first, list):
        for item in arr:
            if is_ragged_v1(item):
                return True
        if len({len(item) for item in arr}) > 1:
            return True
    return False


def is_ragged_v2(arr):
    """Determines whether a given nested array/list is ragged, i.e., whether its 
    subarrays/sublists have inconsistent dimensions, version 2. For instance, 
    for the input '[0, 1, [2, [3, 4, 5]]]', the function returns 'True'.

    :param arr: An array/list to be checked for raggedness
    :type arr: list
    :return: A boolean indicating whether the given nested array/list is ragged
    :rtype: bool
    """

    if not isinstance(arr, list):
        return False
    if not arr:
        return False
    first = arr[0]
    for item in arr[1:]:
        if isinstance(item, list) != isinstance(first, list):
            return True
    if isinstance(first, list):
        n = len(arr)
        for i in range(n):
            if is_ragged_v2(arr[i]):
                return True
            if (i < n - 1) and (arr[i] != arr[i + 1]):
                return True
    return False


def flatten_list_v1(arr):
    """Takes a nested array/list as input and recursively extracts all non-array/list values from it, returning them
    in a single, flattened array/list, version 1, e.g., given an input like [[[3], [4], [5]], [[0.775], [56]]], it will
    produce the flattened array/list [3, 4, 5, 0.775, 56].

    :param arr: An array/list to be flattened
    :type arr: list
    :return: All extracted values
    :rtype: list
    """

    result = []
    for item in arr:
        if item is None:
            continue
        elif isinstance(item, list):
            result.extend(flatten_list_v1(item))
        else:
            result.append(item)
    return result


def flatten_list_v2(arr):
    """Takes a nested array/list as input and recursively extracts all non-array/list values from it, returning them
    in a single, flattened array/list, version 2, e.g., given an input like [[[3], [4], [5]], [[0.775], [56]]], it will
    produce the flattened array/list [3, 4, 5, 0.775, 56].

    :param arr: An array/list to be flattened
    :type arr: list
    :return: All extracted values
    :rtype: list
    """

    result = []
    for item in arr:
        if (item is not None) and isinstance(item, list):
            result.extend(flatten_list_v2(item))
            continue
        result.append(item)
    return result


def get_dims_v1(arr):
    """Computes and returns the dimensions of a given nested array/list, version 1, e.g., when provided with
    an input like [[[3], [5], [6]], [[4], [1], [0.7]]], it will yield the dimensions [2, 3, 1].

    :param arr: An array/list for which dimensions are to be determined
    :type arr: list
    :return: An array/list of integers representing the dimensions of a given input
    :rtype: list
    """

    dims = []
    dims.append(len(arr))
    for item in arr:
        if isinstance(item, list):
            dims.extend(get_dims_v1(item))
        break
    return dims


def get_dims_v2(arr):
    """Computes and returns the dimensions of a given nested array/list, version 2, e.g., when provided with
    an input like [[[3], [5], [6]], [[4], [1], [0.7]]], it will yield the dimensions [2, 3, 1].

    :param arr: An array/list for which dimensions are to be determined
    :type arr: list
    :return: An array/list of integers representing the dimensions of a given input
    :rtype: list
    """

    dims = []
    dims.append(len(arr))
    if isinstance(arr[0], list):
        dims.extend(get_dims_v2(arr[0]))
    return dims


def get_dims_v3(arr):
    """Computes and returns the dimensions of a given nested array/list, version 3, 
    e.g., when provided with an input like [[[3], [5], [6]], [[4], [1], [0.7]]], 
    it will yield the dimensions [2, 3, 1].

    :param arr: An array/list for which dimensions are to be determined
    :type arr: list
    :return: An array/list of integers representing the dimensions of a given input
    :rtype: list
    """

    if not isinstance(arr, list):
        return []
    if not arr:
        return [0]
    return [len(arr)] + get_dims_v3(arr[0])


def extract_array_info_v1(arr):
    """Simultaneously checks whether an array/list is ragged (jagged), then returns both
    a boolean value, i.e., 'True' means ragged, and its dimensions. If it is 'False', 
    which means it is not ragged, then an array/list of dimensions, version 1.
    For example, for the input '[[[1, 2], [3, 4]], [[5, 6], [7, 8]]]', the function 
    returns '([2, 2, 2], False)'; and for '[[1, 2], [3]]', it returns '([], True)'.

    :param arr: An array/list to check whether it is ragged and for which dimensions are to be determined
    :type arr: list
    :return: A tuple of boolean value and array/list of integer values denoting dimensions
    :rtype: tuple
    """

    if not isinstance(arr, list):
        return [], False
    if not arr:
        return [0], False
    n = len(arr)
    first = arr[0]
    for i in range(n):
        if isinstance(arr[i], list) != isinstance(first, list):
            return [], True
    if not isinstance(first, list):
        return False, [n]
    for i in range(n):
        if (i < n - 1) and (len(arr[i]) != len(arr[i + 1])):
            return [], True
    sub_shape, ragged = extract_array_info_v1(first)
    if ragged:
        return [], True
    for item in arr[1:]:
        _, item_ragged = extract_array_info_v1(item)
        if item_ragged:
            return [], True
    return [n] + sub_shape, False


def extract_array_info_v2(arr):
    """Simultaneously checks whether an array/list is ragged (jagged), then returns both
    a boolean value, i.e., 'True' means ragged, and its dimensions. If it is 'False', 
    which means it is not ragged, then an array/list of dimensions, version 2.
    For example, for the input '[[[1, 2], [3, 4]], [[5, 6], [7, 8]]]', the function 
    returns '([2, 2, 2], False)'; and for '[[1, 2], [3]]', it returns '([], True)'.

    :param arr: An array/list to check whether it is ragged and for which dimensions are to be determined
    :type arr: list
    :return: A tuple of boolean value and array/list of integer values denoting dimensions
    :rtype: tuple
    """

    if not isinstance(arr, list):
        return [], False
    if not arr:
        return [0], False
    n = len(arr)
    first = arr[0]
    for item in arr:
        if isinstance(item, list) != isinstance(first, list):
            return [], True
    if not isinstance(first, list):
        return False, [n]
    sub_shape, ragged = extract_array_info_v2(first)
    if ragged:
        return [], True
    for item in arr[1:]:
        item_shape, item_ragged = extract_array_info_v2(item)
        if item_ragged or item_shape != sub_shape:
            return [], True
    return [n] + sub_shape, False


def extract_array_info_v3(arr):
    """Simultaneously checks whether an array/list is ragged (jagged), then returns both
    a boolean value, i.e., 'True' means ragged, and its dimensions. If it is 'False', 
    which means it is not ragged, then an array/list of dimensions, version 3.
    For example, for the input '[[[1, 2], [3, 4]], [[5, 6], [7, 8]]]', the function 
    returns '([2, 2, 2], False)'; and for '[[1, 2], [3]]', it returns '([], True)'.

    :param arr: An array/list to check whether it is ragged and for which dimensions are to be determined
    :type arr: list
    :return: A tuple of boolean value and array/list of integer values denoting dimensions
    :rtype: tuple
    """

    if not isinstance(arr, list):
        return [], False
    if not arr:
        return [0], False
    n = len(arr)
    first = arr[0]
    sub_shape, ragged = extract_array_info_v3(first)
    for item in arr[1:]:
        if isinstance(item, list) != isinstance(first, list):
            return [], True
        if not isinstance(first, list):
            return False, [n]
        if ragged:
            return [], True
        item_shape, item_ragged = extract_array_info_v3(item)
        if item_ragged or item_shape != sub_shape:
            return [], True
    return [n] + sub_shape, False


def base_converter_v1(num, base_num):
    """Converts a decimal number 'num' to its representation in a different base specified by 'base_num'
    using a recursive approach, version 1, e.g., 23 is 10111 in binary.

    :param num: A decimal number to be converted to a different base
    :type num: int
    :param base_num: The base to which the 'num' should be converted (e.g., binary, octal, or hexadecimal)
    :type base_num: int
    :return: A list of remainders representing the converted number
    :rtype: list
    """

    remainder_list = []
    quotient = num // base_num
    remainder = num % base_num
    remainder_list.append(remainder)
    if quotient == 0:
        return remainder_list
    return base_converter_v1(quotient, base_num) + remainder_list


def base_converter_v2(num, base_num):
    """Converts a decimal number 'num' to its representation in a different base specified by 'base_num'
    using a recursive approach, version 2, e.g., 23 is 10111 in binary.

    :param num: A decimal number to be converted to a different base
    :type num: int
    :param base_num: A base to which the 'num' should be converted (e.g., binary, octal, or hexadecimal)
    :type base_num: int
    :return: A list of remainders representing the converted number
    :rtype: list
    """

    remainder_list = []
    while num > 0:
        remainder = num % base_num
        remainder_list.append(remainder)
        num //= base_num
    return remainder_list[::-1]


def rotate_v1(text, key):
    """Encrypts or decrypts a given text using a rotation (Caesar cipher) technique by shifting
    each letter by a specified key. Version 1 stores each character with its replacement in a list.

    :param text: A text to be encrypted or decrypted
    :type text: str
    :param key: An integer value to shift the letters by
    :type key: int
    :return: The original text and the encrypted/decrypted text
    :rtype: tuple
    """

    chars = "abcdefghijklmnopqrstuvwxyz"
    enc_dec = []
    for i in text:
        if i.isalpha():
            if i.isupper():
                rot_num = (chars.index(i.lower()) + key) % len(chars)
                enc_dec.append((i, chars[rot_num].upper()))
                continue
            rot_num = (chars.index(i) + key) % len(chars)
            enc_dec.append((i, chars[rot_num]))
            continue
        enc_dec.append((i, i))
    result_dec = ""
    for _, dec in enc_dec:
        result_dec += dec
    return text, result_dec


def rotate_v2(text, key):
    """Encrypts or decrypts a given text using a rotation (Caesar cipher) technique by shifting
    each letter by a specified key. Version 2 constructs the result directly in a string.

    :param text: A text to be encrypted or decrypted
    :type text: str
    :param key: An integer value to shift the letters by
    :type key: int
    :return: The original text and the encrypted/decrypted text
    :rtype: tuple
    """

    chars = "abcdefghijklmnopqrstuvwxyz"
    result = ""
    for i in text:
        if i.isalpha():
            if i.isupper():
                index = chars.find(i.lower())
                new_index = (index + key) % len(chars)
                result += chars[new_index].upper()
                continue
            index = chars.find(i)
            new_index = (index + key) % len(chars)
            result += chars[new_index]
        else:
            result += i
    return text, result


def rebase(input_base, digits, output_base):
    """Converts a number represented by an array/list of digits from an input base to an output base.

    :param input_base: The base of the input number (must be >= 2)
    :type input_base: int
    :param digits: An array/list of digits representing the number in the input base
    :type digits: list
    :param output_base: The base to convert the number to (must be >= 2)
    :type output_base: int
    :raises ValueError: If the input/output base is less than 2, or if any digit is invalid
    :return: A list of digits representing the number in the output base
    :rtype: list
    """

    if (input_base < 2) or (output_base < 2):
        raise ValueError("Input base and output base must be >= 2!")
    elif (not digits) or all(d == 0 for d in digits):
        return [0]
    elif any(0 > d for d in digits) or any(d >= input_base for d in digits):
        raise ValueError("All digits must satisfy 0 <= d < input base!")
    base_ten = 0
    for e, d in enumerate(digits[::-1]):
        base_ten += d * (input_base ** e)
    remainder_list = []
    while base_ten > 0:
        remainder = base_ten % output_base
        remainder_list.append(remainder)
        base_ten //= output_base
    return remainder_list[::-1]


def is_dominator_v1(arr):
    """The dominator of an array/list is an element that occurs in more than half the size of array, version 1,
    e.g., 7 of [1, 2, 7, 7, 3, 7, 7, 7, 7, 4, 5, 6, 7]. This function returns the dominator of a given array
    if it exists. Otherwise, it returns False.

    :param arr: Input array/list to check for the dominator
    :type arr: list
    :return: The dominator value or not
    :rtype: int or bool
    """

    arr_len = len(arr)
    for val in arr:
        val_count = arr.count(val)
        if val_count > (arr_len / 2):
            return arr.index(val)
    return False


def is_dominator_v2(arr):
    """The dominator of an array is an element that occurs in more than half the size of array, version 2,
    e.g., 7 of [1, 2, 7, 7, 3, 7, 7, 7, 7, 4, 5, 6, 7]. This function returns the dominator of a given array
    if it exists. Otherwise, it returns False.

    :param arr: Input array to check for the dominator
    :type arr: list
    :return: The dominator value or not
    :rtype: int or bool
    """

    arr = array('i', arr)
    arr_len = len(arr)
    for index, val in enumerate(arr):
        val_count = arr.count(val)
        if val_count > (arr_len / 2):
            return index
    return False


def is_dominator_v3(arr):
    """The dominator of an array is an element that occurs in more than half the size of array, version 3,
    e.g., 7 of [1, 2, 7, 7, 3, 7, 7, 7, 7, 4, 5, 6, 7]. This function returns the dominator of a given array
    if it exists. Otherwise, it returns False.

    :param arr: Input array to check for the dominator
    :type arr: list
    :return: The dominator value or not
    :rtype: int or bool
    """

    counter = Counter(arr)
    most_count = counter.most_common(1)[0]
    arr_len = len(list(counter.elements()))
    if most_count[1] > (arr_len / 2):
        return arr.index(most_count[0])
    return False


def is_dominator_v4(arr):
    """The dominator of an array is an element that occurs in more than half the size of array, version 4,
    e.g., 7 of [1, 2, 7, 7, 3, 7, 7, 7, 7, 4, 5, 6, 7]. This function returns the dominator of a given array
    if it exists. Otherwise, it returns False.

    :param arr: Input array to check for the dominator
    :type arr: list
    :return: The dominator value or not
    :rtype: numpy.ndarray or bool
    """

    arr = np.asarray(arr, dtype=np.int64)
    arr_len = arr.size
    for val in np.nditer(arr):
        val_count = np.isin(arr, val).sum()
        if val_count > (arr_len / 2):
            return val
    return False


def is_dominator_v5(arr):
    """The dominator of an array is an element that occurs in more than half the size of array, version 5,
    e.g., 7 of [1, 2, 7, 7, 3, 7, 7, 7, 7, 4, 5, 6, 7]. This function returns the dominator of a given array
    if it exists. Otherwise, it returns False.

    :param arr: Input array to check for the dominator
    :type arr: list
    :return: The dominator value or not
    :rtype: int or bool
    """

    arr = np.asarray(arr, dtype=np.int64)
    arr_len = arr.size
    uni, cou = np.unique(arr, return_counts=True)
    val = cou.max()
    dom = uni[cou == val][0]
    if val > (arr_len / 2):
        return dom
    return False


def _index_at(val, arr):
    for i in range(len(arr)):
        if arr[i] == val:
            yield i


def index_of_v1(arr):
    """The dominator of an array is an element that occurs in more than half the size of array, version 1,
    e.g., 7 of [1, 2, 7, 7, 3, 7, 7, 7, 7, 4, 5, 6, 7]. The function returns a list of indices of the dominator
    if it exists. Otherwise, it returns False.

    :param arr: Input array to check for the dominator
    :type arr: list
    :return: Array of indices of the dominator in the original array
    :rtype: list or bool
    """

    arr_len = len(arr)
    for i in range(arr_len):
        val_count = arr.count(arr[i])
        if val_count > (arr_len / 2):
            return [j for j in _index_at(arr[i], arr)]
    return False


def index_of_v2(arr):
    """The dominator of an array is an element that occurs in more than half the size of array, version 2,
    e.g., 7 of [1, 2, 7, 7, 3, 7, 7, 7, 7, 4, 5, 6, 7]. The function returns a list of indices of the dominator
    if it exists. Otherwise, it returns False.

    :param arr: Input array to check for the dominator
    :type arr: list
    :return: Array of indices of the dominator in the original array
    :rtype: list or bool
    """

    arr_len = len(arr)
    for val in arr:
        val_count = arr.count(val)
        if val_count > (arr_len / 2):
            return [i for i in (j for j in range(arr_len) if arr[j] == val)]
    return False


def index_of_v3(arr):
    """The dominator of an array is an element that occurs in more than half the size of array, version 3,
    e.g., 7 of [1, 2, 7, 7, 3, 7, 7, 7, 7, 4, 5, 6, 7]. The function returns a list of indices of the dominator
    if it exists. Otherwise, it returns False.

    :param arr: Input array to check for the dominator
    :type arr: list
    :return: Array of indices of the dominator in the original array
    :rtype: list or bool
    """

    arr_len = len(arr)
    for val in arr:
        val_count = arr.count(val)
        if val_count > (arr_len / 2):
            return [i for i in (j[0] for j in enumerate(arr) if j[1] == val)]
    return False


def index_of_v4(arr):
    """The dominator of an array is an element that occurs in more than half the size of array, version 4,
    e.g., 7 of [1, 2, 7, 7, 3, 7, 7, 7, 7, 4, 5, 6, 7]. The function returns a list of indices of the dominator
    if it exists. Otherwise, it returns False.

    :param arr: Input array to check for the dominator
    :type arr: list
    :return: Array of indices of the dominator in the original array
    :rtype: list or bool
    """

    arr_len = len(arr)
    for val in arr:
        val_count = arr.count(val)
        if val_count > (arr_len / 2):
            return [i[0] for i in filter(lambda j: j[1] == val, enumerate(arr))]
    return False


def index_of_v5(arr):
    """The dominator of an array is an element that occurs in more than half the size of array, version 5,
    e.g., 7 of [1, 2, 7, 7, 3, 7, 7, 7, 7, 4, 5, 6, 7]. The function returns a list of indices of the dominator
    if it exists. Otherwise, it returns False.

    :param arr: Input array to check for the dominator
    :type arr: list
    :return: Array of indices of the dominator in the original array
    :rtype: list or bool
    """

    arr = np.asarray(arr, dtype=np.int64)
    arr_len = arr.size
    uni, cou = np.unique(arr, return_counts=True)
    val = cou.max()
    dom = uni[cou == val][0]
    if val > (arr_len / 2):
        return np.argwhere(arr == dom).T[0]
    return False


def partition(arr):
    """Partition generator of an array/set, e.g., [[1, 2, 3]], [[1], [2, 3]], [[1, 2], [3]], [[2], [1, 3]],
    [[1], [2], [3]] of set [1, 2, 3].

    ------------------------------------------------------------------------------------------------
    REFERENCE: https://stackoverflow.com/questions/19368375/set-partitions-in-python#answer-30134039
    ------------------------------------------------------------------------------------------------

    :param arr: Input array/set to find the partitions of
    :type arr: list
    :return: Each partition one by one
    :rtype: A generator object
    """

    if len(arr) == 1:
        yield [arr]
        return
    first = arr[0]
    for smaller in partition(arr[1:]):
        for n, subset in enumerate(smaller):
            yield smaller[:n] + [[first] + subset] + smaller[n + 1:]
        yield [[first]] + smaller


def partitions_v1(n):
    """Partition generator of the set {1, 2, 3, ..., n}, version 1.

    :param n: Input number that is the size of set {1, 2, 3, ..., n}
    :type n: int
    :return: Each partition one by one
    :rtype: A generator object
    """

    if n == 0:
        yield []
        return
    for part in partitions_v1(n - 1):
        yield part + [[n]]
        for i in range(len(part)):
            yield part[:i] + [part[i] + [n]] + part[i + 1:]


def partitions_v2(n):
    """Partition generator of the set {1, 2, 3, ..., n}, version 2.

    :param n: Input number that is the size of set {1, 2, 3, ..., n}
    :type n: int
    :return: Each partition one by one
    :rtype: A generator object
    """

    if n == 0:
        yield []
        return
    for part in partitions_v2(n - 1):
        yield part + [[n]]
        for i in range(len(part)):
            new_part = [block[:] for block in part]
            new_part[i].append(n)
            yield new_part


def powerset(arr):
    """All subsets(power set) of an array/set, e.g., [[], [1], [2], [2, 1], [3], [3, 1], [3, 2], [3, 2, 1]]
    of set [1, 2, 3].

    -----------------------------------------------------------------------------------------------------------------------------------------
    REFERENCE: https://stackoverflow.com/questions/464864/get-all-possible-2n-combinations-of-a-list-s-elements-of-any-length#answer-54480126
    -----------------------------------------------------------------------------------------------------------------------------------------

    :param arr: Input array to find the subsets of
    :type arr: list
    :return: All subsets of an array/set
    :rtype: list
    """

    if len(arr) == 0:
        return [[]]
    total_part = []
    for part in powerset(arr[1:]):
        total_part += [part, part + [arr[0]]]
    return total_part


def prime_check_v1(num=2):
    """Function to check whether a number is prime, version 1.

    :param num: Positive integer to check whether it is prime, defaults to 2
    :type num: int
    :return: Boolean that is True if the number is prime, and False otherwise
    :rtype: bool
    """

    if num == 2:
        return True
    else:
        for i in range(2, num):
            if num % i == 0:
                return False
    return True


def prime_check_v2(num=2):
    """Function to check whether a number is prime, version 2.

    :param num: Positive integer to check whether it is prime, defaults to 2
    :type num: int
    :return: Boolean that is True if the number is prime, and False otherwise
    :rtype: bool
    """

    if num == 2:
        return True
    else:
        for i in range(2, isqrt(num) + 1):
            if num % i == 0:
                return False
    return True


def prime_generator():
    """This function is a prime number generator. It computes the next prime from an array of prime numbers
    by checking the next candidate successively.

    :return: Prime number
    :rtype: A generator object
    """

    primes_dict = {}
    i = 1
    num = 2
    while True:
        if all(num % p != 0 for p in iter(primes_dict.values())):
            primes_dict[i] = num
            yield num
        i += 1
        num += 1


def is_prime(num=2):
    """Primality test using 6k+-1 optimization.

    :param num: Positive integer to check whether it is prime, defaults to 2
    :type num: int
    :return: Boolean that is True if the number is prime, and False otherwise
    :rtype: bool
    """

    if num <= 3:
        return num > 1
    elif num % 2 == 0 or num % 3 == 0:
        return False
    else:
        i = 5
        while i ** 2 <= num:
            if num % i == 0 or num % (i + 2) == 0:
                return False
            i += 6
    return True


def primes(num=2):
    """Function returns a list of prime numbers by 'Sieve of Eratosthenes' method.

    :param num: Positive integer up to which prime numbers are found, defaults to 2
    :type num: int
    :return: List of numbers that are prime
    :rtype: numpy.ndarray
    """

    p = np.ones((num,), dtype=bool)
    p[0] = False
    p[1] = False
    for i in range(2, int(num ** 0.5) + 1):
        if p[i]:
            p[i * i::i] = False
    return np.where(p)[0]


def prime_list_v1(num=2):
    """Function returns a list of prime numbers by 'Sieve of Eratosthenes' method, version 1.

    --------------------------------------------------------------------------------------------------------------------------------------------------------------
    REFERENCE: https://github.com/mCodingLLC/VideosSampleCode/blob/master/videos/014_finding_primes_in_python_with_the_sieve_of_eratosthenes/sieve_eratosthenes.py
    --------------------------------------------------------------------------------------------------------------------------------------------------------------

    :param num: Positive integer up to which prime numbers are found, defaults to 2
    :type num: int
    :return: List of numbers that are prime
    :rtype: list
    """

    prime_check = [True] * num
    prime_check[0] = False
    prime_check[1] = False
    for i in range(2, isqrt(num) + 1):
        if prime_check[i]:
            for j in range(i * i, num, i):
                prime_check[j] = False
    return [i for i in range(num) if prime_check[i]]


def prime_list_v2(num=2):
    """Function returns a list of prime numbers by 'Sieve of Eratosthenes' method, version 2.

    :param num: Positive integer up to which prime numbers are found, defaults to 2
    :type num: int
    :return: List of numbers that are prime
    :rtype: list
    """

    result = list(range(2, num + 1))
    if num == 2:
        return result
    else:
        for i in range(2, num + 1):
            for j in range(2, num + 1):
                if i * j <= num and i * j in result:
                    result.remove(i * j)
                else:
                    continue
    return result


def prime_list_v3(num=2):
    """Function returns a list of prime numbers by 'Sieve of Eratosthenes' method, version 3.

    :param num: Positive integer up to which prime numbers are found, defaults to 2
    :type num: int
    :return: List of numbers that are prime
    :rtype: list
    """

    result = list(range(2, num + 1))
    if num == 2 or num == 3:
        return result
    else:
        for i in range(2, num + 1):
            for j in range(2, isqrt(i) + 1):
                if i % j == 0 and i in result:
                    result.remove(i)
    return result


def prime_list_v4(func, num=2):
    """Function returns a list of prime numbers by 'Sieve of Eratosthenes' method, version 4.

    :param func: Primality test criterion to apply on each candidate
    :type func: A callable object
    :param num: Positive integer up to which prime numbers are found, defaults to 2
    :type num: int
    :return: List of numbers that are prime
    :rtype: list
    """

    result = list(range(2, num + 1))
    if num == 2 or num == 3:
        return result
    else:
        for i in range(2, num + 1):
            for j in range(2, isqrt(i) + 1):
                if func(j) and i % j == 0 and i in result:
                    result.remove(i)
    return result


def prime_list_v5(func, num=2):
    """Function returns a list of prime numbers by 'Sieve of Eratosthenes' method, version 5.

    :param func: Primality test criterion to apply on each candidate
    :type func: A callable object
    :param num: Positive integer up to which prime numbers are found, defaults to 2
    :type num: int
    :return: List of numbers that are prime
    :rtype: list
    """

    result = [2]
    if num == 2:
        return result
    elif num == 3:
        result.insert(0, 3)
        return result
    else:
        for i in range(2, num + 1):
            if func(i):
                result.insert(0, i)
    return result


def my_bubble_sort(unsorted_array):
    data_size = len(unsorted_array)
    i = 1
    while i <= data_size:
        for j in range(data_size - 1):
            if unsorted_array[j] > unsorted_array[j + 1]:
                temp_val = unsorted_array[j]
                unsorted_array[j] = unsorted_array[j + 1]
                unsorted_array[j + 1] = temp_val
        i += 1


def bubble_sort_v1(unsorted_array):
    """This function implements 'Bubble Sort' algorithm, version 1.

    :param unsorted_array: Unordered list that the algorithm is applied on
    :type unsorted_array: list
    :return: Sorted list of numbers
    :rtype: list
    """

    n = len(unsorted_array)
    for i in range(n):
        for j in range(n - 1):
            if unsorted_array[j] > unsorted_array[j + 1]:
                unsorted_array[j], unsorted_array[j + 1] = unsorted_array[j + 1], unsorted_array[j]
    return unsorted_array


def bubble_sort_v2(unsorted_array):
    """This function implements 'Bubble Sort' algorithm, version 2.

    :param unsorted_array: Unordered list that the algorithm is applied on
    :type unsorted_array: list
    :return: Sorted list of numbers
    :rtype: list
    """

    for i in range(len(unsorted_array) - 1, 0, -1):
        for j in range(i):
            if unsorted_array[j] > unsorted_array[j + 1]:
                temp_val = unsorted_array[j]
                unsorted_array[j] = unsorted_array[j + 1]
                unsorted_array[j + 1] = temp_val
    return unsorted_array


def selection_sort(unsorted_array):
    """This function implements 'Selection Sort' algorithm.

    :param unsorted_array: Unordered list that the algorithm is applied on
    :type unsorted_array: list
    :return: Sorted list of numbers
    :rtype: list
    """

    n = len(unsorted_array)
    for i in range(n):
        new_array = unsorted_array[i:]
        min_val = min(new_array)
        min_val_index = new_array.index(min_val)
        if new_array[0] != min_val:
            new_array[0], new_array[min_val_index] = min_val, new_array[0]
            unsorted_array[i:] = new_array
    return unsorted_array


def _quick_sort_partition(partition_array, lower_index, upper_index):
    """This is a helper partition function for 'Quick Sort' algorithm to run.

    :param partition_array: Unordered partition list that the algorithm is applied on
    :type partition_array: list
    :param lower_index: Lower index is used to delimit main unsorted array from bottom to create a sub-list to sort
    :type lower_index: int
    :param upper_index: Upper index is used to delimit main unsorted array from top to create a sub-list to sort
    :type upper_index: int
    :return: Upper index
    :rtype: int
    """

    first_index = lower_index
    pivot_val = partition_array[lower_index]
    lower_index += 1
    done = False
    while not done:
        while (lower_index <= upper_index) and (partition_array[lower_index] <= pivot_val):
            lower_index += 1
        while (upper_index >= lower_index) and (partition_array[upper_index] >= pivot_val):
            upper_index -= 1
        if upper_index < lower_index:
            done = True
        else:
            temp_val = partition_array[lower_index]
            partition_array[lower_index] = partition_array[upper_index]
            partition_array[upper_index] = temp_val
    temp_val = partition_array[first_index]
    partition_array[first_index] = partition_array[upper_index]
    partition_array[upper_index] = temp_val
    return upper_index


def quick_sort(unsorted_array, first_index, last_index):
    """This function implements 'Quick Sort' algorithm.

    :param unsorted_array: Unordered list that the algorithm is applied on
    :type unsorted_array: list
    :param first_index: Lower index is used to delimit main unsorted array from bottom to create a sub-list to sort
    :type first_index: int
    :param last_index: Upper index is used to delimit main unsorted array from top to create a sub-list to sort
    :type last_index: int
    :return: Sorted list of numbers
    :rtype: list
    """

    if first_index < last_index:
        pivot_index = _quick_sort_partition(unsorted_array, first_index, last_index)
        quick_sort(unsorted_array, first_index, pivot_index - 1)
        quick_sort(unsorted_array, pivot_index + 1, last_index)
    return unsorted_array


def merge_sort(unsorted_array):
    """This function implements 'Merge Sort' algorithm.

    :param unsorted_array: Unordered list that the algorithm is applied on
    :type unsorted_array: list
    :return: Sorted list of numbers
    :rtype: list
    """

    if len(unsorted_array) > 1:
        middle_val = len(unsorted_array) // 2
        left_array = unsorted_array[:middle_val]
        right_array = unsorted_array[middle_val:]
        merge_sort(left_array)
        merge_sort(right_array)
        i, j, k = 0, 0, 0
        while (i < len(left_array)) and (j < len(right_array)):
            if left_array[i] < right_array[j]:
                unsorted_array[k] = left_array[i]
                i += 1
            else:
                unsorted_array[k] = right_array[j]
                j += 1
                k += 1
        while i < len(left_array):
            unsorted_array[k] = left_array[i]
            i += 1
            k += 1
        while j < len(right_array):
            unsorted_array[k] = right_array[j]
            j += 1
            k += 1
    return unsorted_array
