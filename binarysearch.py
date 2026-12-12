while True:
    try:
        nums = sorted([int(x) for x in input("\nEnter numbers: ").split()])
        if not nums:
            print("List cannot be empty!")
            continue
        target = int(input("Search number: "))
    except ValueError:
        print("Invalid input! Only enter integers.")
        continue

    print("Sorted list:", *nums)

    low, high = 0, len(nums) - 1
    middles = []
    found_idx = -1

    while low <= high:
        mid = (low + high) // 2
        middles.append(str(nums[mid]))

        if nums[mid] == target:
            found_idx = mid
            break
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    print("Middle values checked:", ", ".join(middles))

    if found_idx != -1:
        print(f"Found at position {found_idx + 1} (zero-based index {found_idx}) after {len(middles)} steps")
    else:
        print(f"Not found after {len(middles)} steps")

    if input("\nTest again? (y/n): ").lower() != "y":
        break
