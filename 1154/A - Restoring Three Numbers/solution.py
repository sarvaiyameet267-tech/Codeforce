def main():
    pair_sums = list(map(int, input().split()))
    total = max(pair_sums)
    numbers = [total - pair_sum for pair_sum in pair_sums if total != pair_sum]

    print(*numbers)


if __name__ == "__main__":
    main()
