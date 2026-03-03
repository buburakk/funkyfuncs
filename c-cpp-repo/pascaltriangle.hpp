#ifndef PASCALTRIANGLE_HPP
#define PASCALTRIANGLE_HPP

#include <vector>
#include <algorithm>


std::vector<unsigned int> pastri(unsigned int row_number)
{
    std::vector<unsigned int> row = {1};
    for (unsigned int r = 0; r < row_number - 1; r++)
    {
        unsigned int stop_index = r / 2;
        std::vector<unsigned int> next_row = {1};
        for (unsigned int i = 1; i <= stop_index; i++)
        {
            next_row.push_back(row[i - 1] + row[i]);
        }
        if (r % 2 == 1)
        {
            unsigned int middle = 2 * row[stop_index];
            std::vector<unsigned int> rev = next_row;
            std::reverse(rev.begin(), rev.end());
            row = next_row;
            row.push_back(middle);
            row.insert(row.end(), rev.begin(), rev.end());
        }
        else
        {
            std::vector<unsigned int> rev = next_row;
            std::reverse(rev.begin(), rev.end());
            row = next_row;
            row.insert(row.end(), rev.begin(), rev.end());
        }
    }
    return row;
}

std::vector<unsigned int> pastri_v1(const unsigned int row_number)
{
    std::vector<unsigned int> row = {1};
    for (unsigned int r = 1; r < row_number; r++)
	{
        std::vector<unsigned int> next_row;
        next_row.push_back(1);

        for (std::size_t i = 0; i < row.size() - 1; i++)
		{
            next_row.push_back(row[i] + row[i + 1]);
        }
        next_row.push_back(1);
        row = next_row;
    }
    row.shrink_to_fit();
    return row;
}

std::vector<unsigned int> pastri_v2(const unsigned int row_number)
{
    if (row_number <= 1)
    {
        return std::vector<unsigned int> {1};
    }
    std::vector<unsigned int> prev_row = pastri_v2(row_number - 1);
    std::vector<unsigned int> curr_row = {1};
    for (std::size_t i = 0; i < prev_row.size() - 1; i++)
    {
        curr_row.push_back(prev_row[i] + prev_row[i + 1]);
    }
    curr_row.push_back(1);
    return curr_row;
}

unsigned int pastri_v3(const unsigned int n, const unsigned int d)
{
    if (d == 0 || n == d)
    {
        return 1;
    }
    else if (0 < d && d < n)
    {
        return pastri_v3(n - 1, d - 1) + pastri_v3(n - 1, d);
    }
    else
    {
        return pastri_v3(d, n);
    }
}

#endif // PASCALTRIANGLE_HPP
