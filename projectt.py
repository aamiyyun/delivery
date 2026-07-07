#163288323 номер поcылки
#https://docs.google.com/document/d/1plY_rExAQwcfUvK6MeUOXOsPwYPnk5VFRW02noMOzBQ/edit?usp=sharing - гугл докс

def min_platforms(weights: list[int], limit: int) -> int:
    weights.sort()
    left: int = 0
    right: int = len(weights) - 1
    platforms: int = 0

    while left <= right:
        if weights[left] + weights[right] <= limit:
            left += 1
        right -= 1
        platforms += 1

    return platforms


weights: list[int] = list(map(int, input(). split()))
limit: int = int(input())
print(min_platforms(weights, limit))
