<template>
	<view class="content">
		<button @click="send_data">发送数据给服务器</button>
		<button @click="send_data_stream">发送数据给服务器（流式）</button>
		<button @click="send_agent">发送数据给智能体</button>
		<view>{{msg}}</view>
	</view>
</template>

<script>
	// 这个代码的语法 是javaScript的语法
	export default {
		data() {
			return {
				title: 'Hello',
				msg:"你好666"
			}
		},
		onLoad() {
			
		},
		methods: {
			send_data(){
        // 网络请求
				uni.request({
					url:"http://localhost:8000/chat",
					data:{q:"你好"},
					success: (res) => {
						console.log(res.data)
						this.msg=res.data
					}
				})
			},
			async send_data_stream(){
				//网络请求流式对象
				let url="http://localhost:8000/chat_stream?q=华清远见"
				let res=await fetch(url)//得到一个可读取的流式对象
				// console.log(res)
				let reader=res.body.getReader()//得到这个流式对象的读取工具
				let decoder=new TextDecoder("utf-8")//创建一个二进制数据解码工具
				
				// 循环
				while(true){
					let data1=await reader.read()//读取一次
					if(data1.done){break}//如果没有数据了 就停止循环(读取)
					// console.log(data1)//如果有数据就打印
					let data1_text=decoder.decode(data1.value,{stream:true})// 解析读取出来的二进制数据
					console.log(data1_text)
					this.msg=this.msg+data1_text//把解析的数据拼接到msg变量中(页面就会出现流式渲染的效果)
				}
				
			},
			send_agent(){
				console.log("测试点击按钮是否运行")
				uni.request({
					url:"http://localhost:8000/chat_agent",
					data:{q:"张三多大了？"},
					success:(res) => {
						console.log(res)
						this.msg = res.data
					}
				})
			}
		}
	}
	
</script>

<style>
	
</style>