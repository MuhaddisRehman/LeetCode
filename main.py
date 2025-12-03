def countDigits(num:int):
    count = 0
    while num>0:
        num //= 10
        count+=1
    
    return count
def isEven(num:int):
    return num % 2==0
def findNumbersWithEvenDigits(nums: list[int]):
    count = 0
    for i in nums:
        if isEven(countDigits(i)):
            count+=1
    return count
def main():
    arr =[555,901,482,1771]
    result = findNumbersWithEvenDigits(arr)
    print(result)
    pass
if __name__ == "__main__":
    main()