"""Render the Chinese edition from the same data and drawing primitives as the English edition."""
from pathlib import Path
from functools import lru_cache
import sys,re
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'visuals/wide'))
import canvas as c
from PIL import ImageFont
g=c.g
c.HERE=base/'figures'
c.HERE.mkdir(exist_ok=True)
titles="""算术|终点相同，计数器的读数却不同|每向上走一步，计数器就加上当前的横坐标。
算术|乘法是怎么来的？|计数器只有五个刻度。从零开始走六格，指针停在 1。
局部耦合|一个变量和哪些变量相连？|每个格点有 125 个实变量。图中只画出了其中一个变量的部分连线。
辨认运算规则|频谱相同，响应分布不同|每个点代表一个探测器。同一级台阶上的探测器读数相同。
空间分辨率|网格越细，荷的变化越小吗？|轨道长度和初始波包不变，横轴每向右一格，网格数翻一番。
两种实验|谁能改变网格？|两组实验的轨道不同。身处模拟世界的实验者只能调节发射器。
振幅减半|荷的相对变化量会缩小多少倍？|横轴每向右一格，振幅减半。右表比较各条曲线最后两个点。
离散对称性|五个采样点，恰好漏掉五次振荡|波在相邻探测器之间恰好振荡一周，五个探测器的读数完全相同。
信号传播|连接的刚度不同，波速会差多少？|亮点标出脉冲的峰值位置。左侧数字是按全程测得的速度。
传播方向|圆形波前为什么会变成椭圆？|两边的波传播了同样长的时间。虚线圆供对照。
波速|125 种振动模式的传播特性有多接近？|在长波实验中，交换速率每翻一番，最大偏差约减至原来的四分之一。
时间|哪一帧拍在中间？|图中只画了一个分量。验算受力时要用到附近的全部读数，倒放也符合方程。
物质|波能聚在一起多久？|时间 {time} / 4,000　｜　圆的半径为 50，越亮的地方能量密度越高。
稳定性|把观测时间延长到原来的十倍|以核心形成初期的能量为基准。每个点表示此前十万个时间单位里，半径 100 内的平均能量。
熵|能量集中到一处，运动分散到多种模式|同一次实验的两种统计。每幅图中，颜色越亮，能量越高。
时钟|同一段时间里，两只钟各走了几圈？|用相对论变换设置运动钟的初态，速度为极限速度的 75%。
运动中的时钟|钟的读数与根据轨迹算出的时间相差多少？|实验室过了 80 个时间单位，两种读数只差 0.0013 个时间单位。
束缚|钟能保持稳定吗？|纵轴表示半径 24 以内的内能占初始总内能的比例。
预测|能否预测强脉冲造成的走时误差？|纵轴为走时误差。每个点是 24 个时间单位的平均值，预测值也按同样的方法处理。
时钟的一致性|网格划得更细，两组钟都能达标吗？|数值为脉冲过后走时速率的最大相对偏差，单位为百万分之一。时间步长保持不变。
预测|反向调节惯性，走时偏差也会反向吗？|图中只画了外侧测点的一对钟，每 20 次读数标一个点。检验时用了全部六对钟的所有读数。
引力|两个波团逐渐靠近|上图把位移放大了 30 倍。下图给出实测间距。
引力|距离增加，引力衰减得有多快？|圆点代表七次实验。在测试范围内，两条线几乎重合。
引力|经过物体附近的信号会偏折吗？|曲线示意广义相对论预言的光线偏折。为便于观察，图中放大了偏折角。
空间维数|在哪些维度能用波存下一个比特？|两种旋转方向都能可靠读出才算通过。四维空间里的结果还取决于波包的初始大小。
观测范围|两次采样之间，哪些位置能影响中心点？|连线表示可能影响中心点的格点。观测范围始终只有色框内的三个格点。
观测条件|波速越接近，越容易分辨信号吗？|每个点代表一种介质。虚线标出 90% 的准确率门槛。部分点重叠。""".splitlines()
labels=dict(x.split('|') for x in """Right, then up|先向右，再向上
Up, then right|先向上，再向右
3 right × 2 up|向右 3 步 × 向上 2 步
Here|当前格点
One step away|相邻格点
Same label|编号相同
Original group|原来的群
Alternative group|对照组的群
Detector rank by signed response|按响应值从小到大排列的探测器序号
Peak fractional charge change / parts per million|荷的最大相对变化量（百万分之一）
Spatial cells|网格数
Outside the simulation|从模拟外部看
Inside the simulation|从模拟内部看
Same wave, finer grid|波形不变，网格更细
Same grid, weaker wave|网格不变，振幅减小
Dials|振子数
Predicted|预测值
Measured|实测值
Half the amplitude|振幅减半
What if we add|如果再加两个振子，
two more dials?|结果会怎样？
Peak fractional charge change|荷的最大相对变化量
Relative wave amplitude|相对振幅
Internal cycle|环形排列
The same cycle unrolled|沿圆周展开
Detector readings|探测器读数
Weak links|低刚度
Strong links|高刚度
Mixture A|混合甲
Mixture B|混合乙
Independent lines|各条线独立排列
Shared diagonals|沿对角线共用同一排列
Equal speeds|各方向波速相同
30.65% speed gap|波速相差 30.65%
Largest speed coefficient gap / parts per million|波速系数的最大偏差（百万分之一）
Exchange rate|交换速率
Interacting waves|有相互作用
Free waves|自由传播
Share of early energy retained|核心能量保留比例
Time in millions of units|时间（百万个时间单位）
Energy at 128 positions|128 个位置的能量分布
Kinetic share in three patterns|三种模式各占多少动能
Position|位置
Time|时间
At rest|静止
In motion|运动
Reading minus path prediction / thousandths|读数减去按轨迹推算的时间（千分之一）
Clock 1|时钟 1
Clock 2|时钟 2
Laboratory time since release|停止施力后经过的实验室时间
Internal energy nearby|中心附近的内能占比
Free|自由传播
Interacting|有相互作用
Simulation time|模拟时间
Forecast|预测值
Opposite pulses|两个反向脉冲
One long pulse|一个长脉冲
Shared symmetry|保留对称性
Changed inertia|改变惯性
First grid|原网格
Finer grid|细网格
Pass|通过
Fail|未通过
To pass, all four rhythms must agree within 500 parts per million.|四种振动的计时速率偏差均不超过 0.05%，才算达标。
Change in timing gap / thousandths|走时差的变化量（千分之一）
Prediction|预测值
Separation|间距
Relative acceleration / millionths|相对加速度（百万分之一）
Initial separation|初始间距
Fitted exponent|拟合指数
Inverse square|平方反比律
Scalar model|标量模型
General relativity|广义相对论
Mass|引力源
Fixed width|固定宽度
Matched size|统一特征半径
One step apart|相隔一个时间步
Four steps apart|相隔四个时间步
All inputs in view|所需的格点都在窗口内
Outside sites can contribute|窗口外的格点也能影响中心
Balanced|均衡型
Unbiased|无偏型
Slab|分层型
Cycle|循环型
Original noise|原始噪声
Half the noise|噪声减半
Horizontal Speed gap Vertical Detector accuracy|横轴：波速差异　　　　纵轴：探测器准确率""".splitlines())
orig=c.start
def start(n,topic,title,note):
 i=int(n+(n>5)+(n>24))
 cat,t,m=titles[i-1].split('|')
 if n==6:
  t,m={'What happens to the charge drift?':('振幅减半，荷的相对变化量会怎样？','五个振子时，荷的相对变化量约为原来的八分之一。'),'Astra’s prediction for larger rings':('增加振子数量前，先做预测','按预测，每多两个振子，缩小的倍数就会变成原来的四倍。'),'Now run the simulations':('模拟结果与预测相符吗？','每组都用振幅最小的两次实验计算倍数。')}.get(title,(t,m))
 if n==12:m=m.format(time=note.split()[1])
 if n==13 and title.startswith('Would'):t='这个波团稳定吗？'
 orig(n,cat,t,m)
raw=g.txt
@lru_cache(200)
def font(size,bold,scale):
 return ImageFont.truetype('/System/Library/Fonts/Hiragino Sans GB.ttc',int(size*scale),index=2 if bold else 0)
def txt(x,y,s,size=38,color=c.W,bold=True,anchor='mm',maxw=None):
 s=' '.join(str(s).split())
 s=labels.get(s,s)
 for pattern,target in [(r'Counter (\d+)',r'计数器　\1'),(r'(\d+) distinct values',r'\1 种读数'),(r'Energy inside (.*)',r'圈内能量　\1'),(r'(.*) cycles',r'\1 圈'),(r'(.*)% at 10 million',r'1,000 万时间单位　\1%'),(r'(.*)% at 100 million',r'1 亿时间单位　\1%'),(r'(\d)D',r'\1 维'),(r'(\d+) of 32 pass(?:ed)?',r'通过 \1 / 32')]:
  s=re.sub('^'+pattern+'$',target,s)
 if not re.search('[一-龥]',s):
  if re.search('[a-zA-Z]{2}',s):raise ValueError(s)
  return raw(x,y,s,size,color,bold,anchor,maxw)
 f=font(size,bold,g.S)
 if maxw and f.getlength(s)>maxw*g.S:f=font(int(size*maxw*g.S/f.getlength(s)),bold,g.S)
 g.d.text((x*g.S,y*g.S),s,font=f,fill=color,anchor=anchor)
g.txt=c.txt=txt
c.start=start
import plots, motion, discovery, tests
c.run([motion.order,motion.product,plots.network,plots.detector,plots.resolution,discovery.controls,plots.scaling,plots.sampling,motion.race,motion.fronts,plots.exchange,plots.snapshots,motion.formation,discovery.survival,plots.entropy,motion.dilation,plots.driven,plots.retention,plots.drift,discovery.symmetry,tests.reversal,motion.gravity,tests.inverse,motion.light,tests.memory,discovery.window,tests.observer])
