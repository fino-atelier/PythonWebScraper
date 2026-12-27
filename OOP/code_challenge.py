class Player:
    def __init__(self, name, team):
        self.name = name
        self.xp = 1500
        self.team = team

    def introduce(self):
        print(f"Hello? I'm {self.name} and I'm in {self.team}!")

class Team:
    def __init__(self, team_name):
        self.team_name = team_name
        self.players = []

    def show_players(self):
            for player in self.players:
                player.introduce()

    def add_player(self, name):
        new_player = Player(name, self.team_name)
        self.players.append(new_player)

    # Code Challenge 1: remove_player
    def remove_player(self, name):
        for player in self.players:
            if player.name == name:
                self.players.remove(player)
                return

    # Code Challenge 2: total_xp
    def show_total_xp(self):
        total = 0
        for player in self.players:
            total += player.xp
        print(total)
        # 단순히 xp와 인원 수를 곱해서 산출할 수도 있으나, xp가 변동되는 상황을 고려해 
        # 이 로직을 채택했습니다.

team_x = Team("Team X")
team_blue = Team("Team Blue")

team_x.add_player("Nico")
team_blue.add_player("Lynn")

team_x.add_player("test")
team_blue.add_player("test")

team_x.show_players()
team_blue.show_players()

# Code Challenge 1
team_x.remove_player("test")
team_blue.remove_player("test")

team_x.show_players()
team_blue.show_players()

# Code Challenge 2
team_x.show_total_xp()
team_blue.show_total_xp()