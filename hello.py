# print("successful \t" + candidate)
number_of_candidates = 3
getCandidateDup=[]

def AddCandidate(candidate,age,gender,party):
    storeCandidates = {
        "name":"",
        "age":0,
        "gender":"",
        "party":""
    }
    storeCandidates["name"] = candidate
    storeCandidates["age"] = age
    storeCandidates["gender"] = gender
    storeCandidates["party"] = party
    return storeCandidates
    
while number_of_candidates > 0:
    candidate =input("What is your name? ")
    age = int(input("What is your age? "))
    gender = input("What is your gender? ")
    party = input("What is your party? ")
    getCandidateDup.append(AddCandidate(candidate, age, gender, party))
    for i in getCandidateDup:
        if len(getCandidateDup) > 1:    
            if candidate in i["name"] or candidate in getCandidateDup[-2]["name"]:
                print("Candidate already exists")
                break
            continue
        continue
    else:
        print(AddCandidate(candidate, age, gender, party))
    
    number_of_candidates -= 1