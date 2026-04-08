#we should read all of the data by removing unnessasary charecters and instead of processing all at once we should use generators

import re 

#function
def CreateAGenerator(FilePath):
    with open(FilePath,'r') as file:
        for x in file:
            yield x.strip()

def AllIps():
    IpSet = set()
    LogFile = '/Users/yogeshkosuru/Documents/Python/simulated_alerts_600.txt'
    LogRequied = CreateAGenerator(LogFile) 
    IpPattern = re.compile(r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b')

    with open(LogFile,'r') as file:
        for entry in LogRequied:
            matching = IpPattern.findall(entry)
        
        for unique in matching:
            IpSet.add(unique)
    
    return IpSet



