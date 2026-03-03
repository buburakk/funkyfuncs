#ifndef NDARRAY_HPP
#define NDARRAY_HPP

#include <array>


// Core variadic template to define nested std::array
template<typename T, std::size_t... Dims>
struct NDArray;

// Base case: single dimension
template<typename T, std::size_t N>
struct NDArray<T, N>
{
    using ArrayType = std::array<T, N>;
};

// Recursive case: multiple dimensions
template<typename T, std::size_t N, std::size_t... Args>
struct NDArray<T, N, Args...>
{
    using ArrayType = std::array<typename NDArray<T, Args...>::ArrayType, N>;
};

// Convenient alias for nested array
template<typename T, std::size_t... Dims>
using Array = typename NDArray<T, Dims...>::ArrayType;

#endif // NDARRAY_HPP
