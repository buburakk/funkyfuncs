#ifndef PRINTER_HPP
#define PRINTER_HPP

#include <iostream>
#include <vector>
#include <array>


// Recursive template function
template<typename T>
void print(const T value)
{
    std::cout << value << " ";
}

// Recursive template function for handling vector
template<typename T>
void print(const std::vector<T>& vec)
{
	for (const T& item : vec)
    {
		print(item); // Recursive call for elements of 'vector'
    }
	std::cout << "\n";
}

// Base case: no arguments
inline void print()
{
    std::cout << "\n";
}

// Variadic template function
template<typename T, typename... Args>
inline void print(T first, Args... rest)
{
    std::cout << first << " ";
    print(rest...); // Recursive call
}

// Overload for std::vector container
template<typename T>
void print(const std::vector<T>& vec)
{
    for (const T& item : vec)
	{
        std::cout << item << " ";
    }
    std::cout << "\n";
}

// Overload for std::array container
template<typename T, std::size_t N>
void print(const std::array<T, N>& arr)
{
    for (const T& item : arr)
	{
        std::cout << item << " ";
    }
    std::cout << "\n";
}

// Overload for C-style array
template<typename T, std::size_t N>
void print(const T (&arr)[N])
{
    for (const T& item : arr)
	{
        std::cout << item << " ";
    }
    std::cout << "\n";
}

#endif // PRINTER_HPP
