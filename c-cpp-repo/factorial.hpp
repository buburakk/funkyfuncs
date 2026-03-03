#ifndef FACTORIAL_HPP
#define FACTORIAL_HPP


template<int N>
struct Factorial
{
    // This is an application of recursive template use with 'struct' option.
    enum { value = N * Factorial<N - 1>::value };
};

template<>
struct Factorial<1>
{
    enum { value = 1 };
};

unsigned int factorial(const unsigned int num)
{
	if (num <= 1)
	{
		return 1;
	}
	return num * factorial(num - 1);
}

#endif // FACTORIAL_HPP
