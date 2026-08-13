from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self, message):
        pass

class EmailNotification(Notification):
    def send(self,message):
        print("Sending Email:",message)

class SMSNotification(Notification):
    def send(self,message):
        print("Sending SMS:",message)


class WhatsAppNotification(Notification):
    def send(self,message):
        print("Sending WhatsApp:",message)

class PushNotification(Notification):
    def send(self,message):
        print("Sending Push Notification:",message)

email=EmailNotification()
sms=SMSNotification()
whatsapp=WhatsAppNotification()
push=PushNotification()
notifications=[email,sms,whatsapp,push]
for notification in notifications:
    notification.send("Your order has been confirmed")