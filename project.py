import sys
import time


class Colors:
    SPLIT = '\033[93m'
    MERGE = '\033[94m'
    RESULT = '\033[92m'
    HEADER = '\033[95m'
    ERROR = '\033[91m'
    BOLD = '\033[1m'
    END = '\033[0m'


def main():
    print("Enter the numbers you want to sort, separated by space.")

    print("----------------------------------------------------------")
    numbers = input()

    nums = check_input(numbers)
    print("\n✅ Do you want to visualize Merge Sort on this array?")

    print("[1] Yes, start sorting")
    print("[2] No, Close the program")
    print("----------------------------------------------------------")
    check = int(input())

    if check == 2:
        sys.exit(f"{Colors.ERROR}The Program is Close.{Colors.END}")

    print(f"\n{Colors.HEADER}{Colors.BOLD}Initial Array:{Colors.END} {nums}\n")
    merge_sort(0, len(nums) - 1, nums)
    print(f"\n{Colors.HEADER}{Colors.BOLD}Final Sorted Array:{Colors.END} {nums}")


def check_empty(numbers):
    return numbers == ""


def check_digits(numbers):
    allnums = numbers.split(" ")

    store = []
    for val in allnums:
        if not val.isdigit():
            return False
        store.append(int(val))

    return store




def check_input(numbers):
    nums = []

    if check_empty(numbers):
        print("\n----------------------------------------------------------")
        sys.exit(f"{Colors.ERROR}Please enter at least one number before starting merge sort.{Colors.END}")

    if not check_digits(numbers):
        print("\n----------------------------------------------------------")
        sys.exit(f"{Colors.ERROR}❌ Invalid input detected. Only numbers are allowed.{Colors.END}")
    else:
        nums = check_digits(numbers)

    return nums


def merge_sort(L, R, nums, space=0):
    if L >= R:
        return

    mid = (L + R) // 2
    print("  " * space +
          f"{Colors.SPLIT}Splitting {nums[L:R+1]} into {nums[L:mid+1]} & {nums[mid+1:R+1]}{Colors.END}")
    time.sleep(0.1)

    merge_sort(L, mid, nums, space+1)
    merge_sort(mid+1, R, nums, space+1)
    merge(L, mid, R, nums, space)


def merge(L, mid, R, nums, space):
    left = nums[L:mid+1]
    right = nums[mid+1:R+1]
    print("  " * space + f"{Colors.MERGE}Merging {left} & {right}{Colors.END}")

    temp = []
    L1, R1 = L, mid
    L2, R2 = mid + 1, R

    while L1 <= R1 and L2 <= R2:
        if nums[L1] < nums[L2]:
            temp.append(nums[L1])
            L1 += 1
        else:
            temp.append(nums[L2])
            L2 += 1

    while L1 <= R1:
        temp.append(nums[L1])
        L1 += 1

    while L2 <= R2:
        temp.append(nums[L2])
        L2 += 1

    for i in range(len(temp)):
        nums[L+i] = temp[i]

    print("  " * space + f"{Colors.RESULT}→ Result after merge: {nums[L:R+1]}{Colors.END}\n")
    time.sleep(0.1)


if __name__ == "__main__":
    main()
