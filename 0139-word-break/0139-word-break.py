class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        #start small (single letter), search for words with that substring
        #If any future words contain that substring, we can automatically say they're false
        #Word dict is also only 1000 elements so we could search through wordDict for words in the string, then use that and mark subwords false
        wordDict = set(wordDict)
        searched = {}
        def Search(s):
            length = 1
            #If length 0, then we know that it is the end of the word so this search evaluates to true
            if len(s) == 0:
                return True
            while length <= len(s):
                #If this prefix is a word in the dict
                if s[:length] in wordDict:
                    #if suffix has been searched and is true, we can just return true
                    if s[length:] in searched and searched[s[length:]] == True:
                        return True
                    #If we have added it in searched as False, we can return continue our search
                    elif s[length:] in searched:
                        length += 1
                        continue
                    #If the search returned True, we can return True and add it to our searched
                    if (Search(s[length:])):
                        searched[s[:length]] = True
                        return True
                    #If it wasnt true, then we continue the search by adding 1 to length and searching again
                    #Also add as false in list
                    searched[s[length:]] = False
                    
                length += 1
            #If we are returning this suffix as false, we can add it as false to the list as well
            searched[s] = False
            return False

        return Search(s)
