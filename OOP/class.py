class Puppy:
    # Setting data / 입력 담당
    def __init__(self, name, breed): # 첫 argument인 self는 python이 호출하는 필수 argument이나, 이후에 class 호출 시에는 따로 서술하지 않는다.
        # Property Setting
        self.name = name
        self.age = 0.1
        self.breed = breed
    
    # Accessing data / Customizing / 출력 담당
    def __str__(self):
        return f"{self.breed} puppy named {self.name}"

# Puppy class의 instance(object) 생성
ruffus = Puppy(name="Ruffus", breed="Beagle")
bibi = Puppy(name="Bibi", breed="Dalmatian")

print(ruffus)
print(bibi)