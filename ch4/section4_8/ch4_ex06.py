"""ch4_ex06.py
実行したとき、プレイヤーがx方向に1歩進める状態であれば"Go!"を、
x方向にブロックがあって進めないときは"Stop!"をチャットに表示するプログラムを作ってみましょう。
"""
from mcpi.minecraft import Minecraft

mc = Minecraft.create()

pos=mc.player.getTilePos()
blockid=mc.getBlock(pos.x+1,pos.y,pos.z)
block=mc.getBlock(pos.x+1,pos.y+1,pos.z)
if blockid==0 and block==0:
    mc.postToChat("Go")
else:
    mc.postToChat("Stop")   