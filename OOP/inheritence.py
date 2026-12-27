class Dog:
    def __init__(self, name, age, breed):
        self.name = name
        self.age = age
        self.breed = breed

    def sleep(self):
        print("zzz...")

class Puppy(Dog):
    def __init__(self, puppy_name, puppy_breed):
        # 부모 클래스인 Dog을 참조
        # super()을 이용해 부모 클래스인 Dog의 __init__() 메소드를 호출
        # super()은 부모 클래스에 접근하게 해줌
        super().__init__(
            name=puppy_name, 
            age=0.1,
            breed=puppy_breed
            # 부모 <- 자손
        )
        # 개별 특성 정의
        self.aggresive = False
        
    def woof_woof(self):
        print("Woof Woof!")

class GuardDog(Dog):
    def __init__(self, guarddog_name, guarddog_breed):
        # 부모 클래스인 Dog을 참조
        super().__init__(
            name=guarddog_name,
            age=5,
            breed=guarddog_breed
            # 부모 <- 자손
        )
        # 개별 특성 정의
        self.aggresive = True

    def rrrr(self):
        print("Stay away!")
# Puppy class의 instance(object) 생성
ruffus = GuardDog(guarddog_name="Ruffus", guarddog_breed="Beagle")
bibi = Puppy(puppy_name="Bibi", puppy_breed="Dalmatian")

ruffus.rrrr()
bibi.woof_woof()

ruffus.sleep()
bibi.sleep()

print(ruffus.aggresive)
print(bibi.aggresive)

# 접근 vs 호출
# 상속(Inheritence)