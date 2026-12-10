def binary_search(values: list[int], target: int) -> tuple[int, int, list[int]]:
    """
    Performs binary search on a sorted list of integers.
    Returns (zero_based_index, steps_taken, middle_values_checked).
    Index is -1 if not found.
    """
    low = 0
    high = len(values) - 1
    steps = 0
    checked_middles: list[int] = []

    while low <= high:
        mid = (low + high) // 2
        mid_val = values[mid]
        checked_middles.append(mid_val)
        steps += 1

        if mid_val == target:
            return mid, steps, checked_middles
        elif mid_val < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1, steps, checked_middles


def parse_and_validate_list(raw_input: str) -> tuple[bool, list[int], str]:
    """
    Validates that input is non-empty and contains only integers,
    then sorts the list in ascending order for binary search.
    """
    tokens = raw_input.strip().split()
    if not tokens:
        return False, [], "Error: List cannot be empty. Please enter integers separated by spaces."

    numbers: list[int] = []
    for token in tokens:
        try:
            numbers.append(int(token))
        except ValueError:
            return False, [], f"Error: '{token}' is not a valid integer."

    sorted_numbers = sorted(numbers)
    return True, sorted_numbers, ""


def parse_target(raw_target: str) -> tuple[bool, int, str]:
    """Validates that the search target is a single integer."""
    cleaned = raw_target.strip()
    try:
        return True, int(cleaned), ""
    except ValueError:
        return False, 0, f"Error: '{cleaned}' is not a valid target integer."


def main() -> None:
    while True:
        while True:
            raw_list = input("Enter list of integers (space-separated): ")
            is_valid, values, error_msg = parse_and_validate_list(raw_list)
            if is_valid:
                break
            print(error_msg)

        while True:
            raw_target = input("Enter target number to search: ")
            target_ok, target, target_err = parse_target(raw_target)
            if target_ok:
                break
            print(target_err)

        print(f"Sorted list used for binary search: {' '.join(str(x) for x in values)}")

        index, steps, checked_middles = binary_search(values, target)
        middles_str = ", ".join(str(x) for x in checked_middles)
        print(f"Middle values checked: {middles_str}")

        if index != -1:
            one_based_pos = index + 1
            step_word = "step" if steps == 1 else "steps"
            print(
                f"Found at position {one_based_pos} (zero-based index {index}) after {steps} {step_word}"
            )
        else:
            step_word = "step" if steps == 1 else "steps"
            print(f"Not found after {steps} {step_word}")

        choice = input("\nDo you want to test another sample? (y/n): ").strip().lower()
        if choice not in ("y", "yes"):
            print("Exiting program.")
            break


if __name__ == "__main__":
    main()