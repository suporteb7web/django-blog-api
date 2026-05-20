from rest_framework import serializers

def no_badword(value):
    badwords = ['palavrao1', 'palavrao2']
    for w in badwords:
        if w in value.lower():
            raise serializers.ValidationError("It has bad words")