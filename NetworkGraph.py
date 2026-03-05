class FriendNetwork:
    def add_friend(self, user, friend):
        if friend not in user.friends:
            user.friends.push(friend)
        else:
            print(user.name, "is already friends with", friend.name)

    def remove_friend(self, user, friend):
        if friend in user.friends:
            i = index(friend)

            newHalfOne = user.friends[:i]
            newHalfTwo = user.friends[i+1:]
            user.friends = newHalfOne + newHalfTwo
        else:
            print(user.name, "isn't friends with", friend.name)
