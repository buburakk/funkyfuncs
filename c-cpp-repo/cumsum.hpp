#ifndef CUMSUM_HPP
#define CUMSUM_HPP


template<typename T>
typename std::enable_if<std::is_integral<T>::value, int>::type
cumsum_v1(const T num)
{
    if (num <= 1) // Termination condition
    {
        return 1;
    }
    return num + cumsum_v1(num - 1);
}

template<typename T>
typename std::enable_if<!std::is_integral<T>::value, int>::type
cumsum_v1(const T num)
{
    // Handle non-integer types here (or provide an appropriate implementation).
    // For now, we'll return 0 as a default value.
    return 0;
}

unsigned int cumsum_v2(const unsigned int num)
{
	if (num <= 1)
	{
		return 1;
	}
	return num + cumsum_v2(num - 1);
}

#endif // CUMSUM_HPP
