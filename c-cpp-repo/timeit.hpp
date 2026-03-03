#ifndef TIMEIT_HPP
#define TIMEIT_HPP

#include <iostream>
#include <chrono>


struct Timeit
{
    std::chrono::time_point<std::chrono::steady_clock> start, end;
    std::chrono::duration<float> duration;
    Timeit()
    {
        start = std::chrono::steady_clock::now();
    }
    ~Timeit()
    {
        end = std::chrono::steady_clock::now();
        duration = end - start;
        std::cout << "\nTimeit took: " << duration.count() << " seconds!\n";
    }
};

#endif // TIMEIT_HPP
