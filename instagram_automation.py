from instabot import Bot
bot=Bot()
bot.login()
bot.follow()
bot.unfollow()
bot.upload_photo()
bot.send_message()
follower=bot.get_user_followers()
for folwer in follower:
    print(bot.get_user_info(folwer))