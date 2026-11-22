"""ch4_mc03.py
雪の上、または水の中にいるときに実行すると、Minecraftのチャットに"Cold!"と表示し、
それ以外の場合は"Nice temp!"と表示するプログラムを作ってみましょう。
（雪ブロックのID：78、水ブロックのID：9）
"""
from mcpi.minecraft import Minecraft

mc = Minecraft.create()

# mc.player.getTilePos()を使ってプレイヤーの位置情報を取得し、変数posに代入する
pos=mc.player.getTilePos()

# mc.getBlock()を使って、ブロック情報を取得し、変数block_idに代入する
block_id=mc.getBlock(pos.x,pos.y,pos.z)

# もし、block_idが78、または9なら
if block_id==78 or block_id==9:
    # mc.postToChat()を使って"Cold!"と表示する
    mc.postToChat("Cold!")
# でなければ
else:
    # mc.postToChat()を使って"Nice temp!"と表示する
    mc.postToChat("Nice temp!")