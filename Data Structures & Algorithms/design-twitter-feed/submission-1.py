class Twitter:

    def __init__(self):
        self.feed = {}        
        self.count = 0
        self.follower = {}

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.feed:
            self.feed[userId] = []
        
        self.feed[userId].append((tweetId, self.count))
        self.count+=1

    def getNewsFeed(self, userId: int) -> List[int]:
        news = []
        if userId not in self.follower and userId not in self.feed:
            return []
        if userId in self.feed:
            news = news + self.feed[userId]
        if userId in self.follower:
            for ids in self.follower[userId]:
                if ids in self.feed:
                    news = news + self.feed[ids]

        
        return [ids for ids, _ in sorted(news, key = lambda p : -p[1])[:10]]

    

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follower.setdefault(followerId, {})
        if followeeId not in self.follower[followerId]:
            self.follower[followerId][followeeId] = True
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.follower and followeeId in self.follower[followerId]:
            del self.follower[followerId][followeeId]
        
