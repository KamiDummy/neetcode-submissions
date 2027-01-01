class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        result = len(students)
        counter = Counter(students)

        for sandwich in sandwiches:
            if counter[sandwich]:
                counter[sandwich] -= 1
                result -=1
            else:
                break
        return result