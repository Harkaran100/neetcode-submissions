class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        # if +  remove all following until @
        #if . in name ignore
        # add valid email to set
        # return count of set
        validEmailSet = set()
        for email in emails:
            validEmail = []
            char = 0
            while char < len(email):
                if email[char] == '.': # skip
                    char += 1
                elif email[char] == '+': # skip until @
                    while email[char] != '@':
                        char += 1
                elif email[char] == '@':
                    validEmail.append('@')
                    char += 1
                    break
                else: # all else
                    validEmail.append(email[char])
                    char += 1
            # we are now past ther @
            validEmail.append(email[char:]) # entire end
            validEmailStr = ''.join(validEmail)
            validEmailSet.add(validEmailStr)
        return len(validEmailSet)

                    
        