import subprocess
import random
import time

CORE_EXE = "sorter_core.exe"

def run_cpp(numbers):
    input_data = " ".join(map(str, numbers)) + "\n"
    start = time.perf_counter()
    result = subprocess.run(
        [CORE_EXE],
        input=input_data,
        capture_output=True,
        text=True,
        check=True
    )
    elapsed = time.perf_counter() - start
    output_numbers = list(map(int, result.stdout.strip().split()))
    return output_numbers, elapsed

def run_python(numbers):
    start = time.perf_counter()
    result = sorted(numbers)
    elapsed = time.perf_counter() - start
    return result, elapsed

def main():
    n = 100000
    numbers = [random.randint(0, 1_000_000) for _ in range(n)]

    cpp_result, cpp_time = run_cpp(numbers)
    py_result, py_time = run_python(numbers)

    print(f"Number of elements: {n}")
    print(f"C++ time: {cpp_time:.6f} s")
    print(f"Python time: {py_time:.6f} s")
    print(f"Results match: {cpp_result == py_result}")

if __name__ == "__main__":
    main()