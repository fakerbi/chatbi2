<template>
	<!-- 顶部排版-->
	<view class="topbar">
		<!-- 状态栏 占位透明 显示手机电量信号等 -->
		<view class="status_bar"></view>
		<!-- 导航条 -->
		<view class="nav_bar">
			<image class="nav_bar_img" src="/static/caidan.png" mode=""></image>
			<view class="nav_bar_title">数据分析智能体助手</view>
		</view>
	</view>
	<scroll-view class="content" scroll-y="true">
		<view v-for="el in arr">
			<view v-if="el.flag==0" class="left_content">
				<image class="touxiang" src="/static/left.jpg" mode=""></image>
				<view class="text">{{el.text}}</view>
			</view>
			<view v-if="el.flag==1" class="right_content">
				<view class="text">{{el.text}}</view>
				<image class="touxiang" src="/static/right.png" mode=""></image>
			</view>
		</view>
		
		
	</scroll-view>
	
	<view class="bottom_bar">
		<input class="chat_input" type="text" v-model="msg">
		<view class="send_btn" @click="send_data">发送</view>
	</view>
</template>

<script>
	export default {
		data(){
			return{
				msg:"1",
				arr:[
					{flag:0,text:"你好,帮我做个数据分析"},
					{flag:1,text:"你好,帮我做个数据分析"},
					{flag:0,text:"你好111"},
					{flag:1,text:"你也好222"},
					{flag:0,text:"ai"},
					{flag:1,text:"你好,帮我做个数据分析"}
				]
			}
		},
		methods:{
			send_data(){
				console.log(this.msg)
				// 获取用户输入的数据
				let user_input=this.msg
				// 把它显示到滚动条上面去
				this.arr.push({flag:1,text:user_input})
				// 清空输入框
				this.msg=""
				// 把用户输入的信息发给服务器
				uni.request({
					timeout:600000,
					url:"http://10.32.117.79:8000/chat_agent",
					data:{q:user_input},
					success: (res) => {
						console.log(res)//服务器返回的信息
						// 把服务器返回的数据显示到滚动条
						this.arr.push({flag:0,text:res.data})
						
					}
				})
			}
		}
	}
</script>

<style>
	.box{
		padding: 10rpx;
		background-color: salmon;
		margin: 10rpx;
	}
	.topbar{
		/* rpx是一种长度单位 默认一个手机的屏幕宽度是750rpx 
		大约2rpx约等于1px
		*/
		width: 750rpx;
		height: 128rpx;
		background-color: rgb(240,240,240);
	}
	.status_bar{
		width: 750rpx;
		height: 40rpx;
		/* background-color: darkblue; */
	}
	.nav_bar{
		width: 750rpx;
		height: 88rpx;
		background-color: rgb(240,240,240);
		/* 让它的儿子们横着排列 */
		display: flex;
		justify-content: flex-start;
	}
	.nav_bar_img{
		width: 60rpx;
		height: 60rpx;
		margin-left: 10rpx;
	}
	.nav_bar_title{
		width: 500rpx;
		height: 60rpx;
		/* background-color: salmon; */
		margin-left: 50rpx;
		text-align: center;
	}
	.content{
		width: 750rpx;
		height: 1120rpx;
		background-color: rgb(248,248,248);
	}
	.left_content{
		width: 750rpx;
		/* height: 70rpx; */
		/* background-color: saddlebrown; */
		/* 让它的儿子们横着排列 */
		display: flex;
		justify-content: flex-start;
		margin-top: 20rpx;
	}
	.touxiang{
		width: 60rpx;
		height: 60rpx;
		margin-left: 10rpx;
		margin-right: 10rpx;
		border-radius: 10rpx;
	}
	/* .text{
		background-color: rgb(230,230,230);
		max-width: 620rpx;
		margin-left: 10rpx;
	} */
	.left_content .text{
		background-color: rgb(245,245,245);
		max-width: 620rpx;
		margin-left: 10rpx;
		border-radius: 10rpx;
		
	}
	.right_content .text{
		background-color: green;
		max-width: 620rpx;
		margin-left: 10rpx;
		border-radius: 10rpx;
		padding: 10rpx;
		color: rgb(220,220,220);
	}
	.right_content{
		width: 750rpx;
		/* height: 70rpx; */
		/* background-color: saddlebrown; */
		margin-top: 10rpx;
		/* 让它的儿子们横着排列 */
		display: flex;
		justify-content: flex-end;
		
	}
	
	.bottom_bar{
		width: 750rpx;
		height: 82rpx;
		background-color: rgb(240,240,240);
		display: flex;
		justify-content: flex-start;
	}
	.chat_input{
		width: 590rpx;
		height: 68rpx;
		background-color: white;
		margin-left: 30rpx;
		margin-top: 10rpx;
		border-radius: 10rpx 0rpx 0rpx 10rpx;
	}
	
	.send_btn{
		width: 100rpx;
		height: 68rpx;
		background-color: green;
		margin-top: 10rpx;
		border-radius: 0rpx 10rpx 10rpx 0rpx;
		line-height: 68rpx;
	}
</style>