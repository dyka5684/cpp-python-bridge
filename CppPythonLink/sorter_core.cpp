#include <iostream>
#include <vector>
#include <algorithm>

int main() {
    std::vector<int> nums;
    int x;
    while (std::cin >> x) {
        nums.push_back(x);
    }

    std::sort(nums.begin(), nums.end());

    for (size_t i = 0; i < nums.size(); ++i) {
        if (i > 0) std::cout << ' ';
        std::cout << nums[i];
    }
    std::cout << '\n';
    return 0;
}