import time
from plyer import notification
if __name__ == "__main__":
    while True:
        notification.notify(
            title="Please Drink Water and make ur Skin better!!",
            message=" Drinking enough water balances your skins oil levels, reducing clogged pores and breakouts. Staying hydrated helps prevent adult acne caused by stress, pollution, and busy lifestyles.",
            timeout=5
        )
        # wait 1 hour before showing again
        time.sleep(3600)
        # time.sleep(10)
        
