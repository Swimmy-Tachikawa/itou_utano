"""ch4_mc01.py
雪の上にいるときに実行すると、その雪を溶かして水ブロックに変えてしまうプログラムを作ってみましょう。
（雪ブロックのID：78、水ブロックのID：9）
"""
from mcpi.minecraft import Minecraft

mc = Minecraft.create()

# mc.player.getTilePos()を使ってプレイヤーの位置情報を取得し、変数posに代入する
pos=mc.player.getTilePos()

# mc.getBlock()を使ってブロック情報を取得し、変数block_idに代入する
block_id=mc.getBlock(pos.x,pos.y,pos.z)

# もし、block_idが78なら
mc.setBlock(pos.x,pos.y,pos.z,78 )
if block_id==78:
    # mc.setBlock()を使って水ブロックに変更する
    mc.setBlock(pos.x,pos.y,pos.z,9)
