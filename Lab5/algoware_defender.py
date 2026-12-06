"""
You are working for a new cybersecurity company “AlgoWare Defender” on a decoding tool.
The decoding tool is meant to help reverse a nefarious one way encoding scheme of letters to digits.

The encoding scheme coverts letter strings into numeric strings by
converting each letter to a digit based on its place in the alphabet.

Here is the encoding table
A : 1
B : 2
…
Z : 26

For example, the string ZAB maps to 2612.

The nefarious part of this scheme is that it is not reversible!

However, if you are given 2612 this could be decoded in multiple ways

26 1 2 = ZAB
2 6 12 = BFL
2 6 1 2 = BFAB
26 12 = ZL

AlgoWare Defender’s decoding tool will have a few components; you are working on the first piece:
determining how many decodings are possible. For example, there are 4 decodings for 2612

You must write a function: findNumDecodings
which when given a string of digits returns the number of possible decodings.

Your program must be efficient and must use dynamic programming.

You must also provide an explanation of the running time of your code

Code Author: Tenzing Lobden

Running Time Analysis
--------------------
O(n) because we have to initialize the dp array which is O(n) + 1 = O(n). 
Initializing the base case is O(1) and then the loop iteratres through the remaining dp indexes which is O(n).
Inside the loop we extract the single digit and two digit encoding which is O(1) for each operation.
The if statement comparisons are also O(1) and then adding to the dp array is O(1).
So in the loop is O(1) time complexity all together
so in total for the algorithm it's O(n) + O(n) * O(1) = O(n).
"""

def find_num_decodings(string: str):
    # if string is empty return 1
    if len(string) == 0:
        return 1

    # initialize the dp array
    dp = [0] * (len(string) + 1)

    # base cases
    dp[0] = 1
    # a single digit has one decoding unless it is 0
    dp[1] = 1 if string[0] != "0" else 0

    # iterate for the remaining dp indexes until the end of the string
    for i in range(2, len(string) + 1):
        # use i-1 because we are iterating through the DP array
        # the DP array has indexes from 0 to len(string)
        # while the string has indexes from 0 to len(string)-1
        # dp[0] is the empty string, which has one valid decoding
        # dp[1] = possible number of decoding for the first character (string[0])
        # dp[2] = possible number of decoding for the second character (string[0] + stirng[1] or seperataly string[0:2])
        one_digit = int(string[i-1])
        two_digit = int(string[i-2:i])

        # check for single encoding first and check if the value is between 1 and 9 inclusive for valid number
        if 1 <= one_digit <= 9:
            # add the number of decodings before the last digit
            dp[i] += dp[i - 1]

        # check for two digit encoding and check if the value is between 10 and 26 for valid number
        if 10 <= two_digit <= 26:
            # add the number of decodings before the last two digits
            dp[i] += dp[i - 2]

    # return the number of possible decoding from dp array
    return dp[len(string)]

class TestFindNumDecodings:
    def run_unit_tests(self):
        self.test_example()
        self.test_empty()
        self.test_single()
        self.test_double()
        self.test_invalid_1()
        self.test_invalid_2()
        self.test_normal_1()
        self.test_normal_2()
        self.test_normal_3()
        self.test_many_ones()

    def print_test_result(self, test_name, result):
        color = "\033[92m" if result else "\033[91m"
        reset = "\033[0m"
        print(f"{color}[{result}] {test_name}{reset}")

    def test_answer(self, test_name, result, expected):
        if result == expected:
            self.print_test_result(test_name, True)
        else:
            self.print_test_result(test_name, False)
            print(f"Expected: {expected} \nGot:      {result}")

    def test_example(self):
        result = find_num_decodings("2612")
        expected_answer = 4

        self.test_answer("test_example", result, expected_answer)

    def test_empty(self):
        result = find_num_decodings("")
        expected_answer = 1

        self.test_answer("test_empty", result, expected_answer)

    def test_single(self):
        result = find_num_decodings("8")
        expected_answer = 1

        self.test_answer("test_single", result, expected_answer)

    def test_double(self):
        result = find_num_decodings("25")
        expected_answer = 2

        self.test_answer("test_double", result, expected_answer)

    def test_invalid_1(self):
        result = find_num_decodings("0")
        expected_answer = 0

        self.test_answer("test_invalid_1", result, expected_answer)

    def test_invalid_2(self):
        result = find_num_decodings("1200")
        expected_answer = 0

        self.test_answer("test_invalid_2", result, expected_answer)

    def test_normal_1(self):
        result = find_num_decodings("123456789")
        expected_answer = 3

        self.test_answer("test_normal_1", result, expected_answer)

    def test_normal_2(self):
        result = find_num_decodings("1011121314151617181920212223242526")
        expected_answer = 86528

        self.test_answer("test_normal_2", result, expected_answer)

    def test_normal_3(self):
        result = find_num_decodings("1232020410105")
        expected_answer = 3

        self.test_answer("test_normal_3", result, expected_answer)

    def test_many_ones(self):
        result = find_num_decodings("1111111111111111111111111111111111111111")
        expected_answer = 165580141

        self.test_answer("test_many_ones", result, expected_answer)


if __name__ == '__main__':
    test_runner = TestFindNumDecodings()
    test_runner.run_unit_tests()
