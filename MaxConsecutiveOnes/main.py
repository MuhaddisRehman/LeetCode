
def findMaxConsecutiveOnes( nums: list[int]) -> int:
    number_of_ones = 0
    max = 0
    for i in range (0,len(nums)):
        if nums[i] == 1:
            number_of_ones+=1
        else:
            if number_of_ones>max:
                max = number_of_ones
            number_of_ones=0
    if number_of_ones>max:
        max = number_of_ones
    
    return max
def main():
    arr = [1,1,0,1,1,1]
    result = findMaxConsecutiveOnes(arr)
    print(result)

if __name__ == "__main__":
    main()