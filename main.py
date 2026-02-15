class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        answer=''

        for el in zip(word1, word2):
            answer+=el[0]+el[1]
        if len(word1)>len(word2):
            return (answer+word1[len(word2):])
        elif len(word2)>len(word1):
            return(answer+word2[len(word1):])
        else: return(answer)