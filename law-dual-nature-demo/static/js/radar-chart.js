/**
*[高级功能 - 离线雷达图渲染器]
*此文件为实现离线雷达图canvas绘制逻辑，无需依赖plotly等外部库。
*当前为优先保证项目的稳定性和论文进度，暂采取更简单的Boostrap进度条方案进行数据展示。
*
*未来扩展计划：
*1.当前核心论文完成后，可取消此处注释，并在HTML中恢复调用。
*2.可进一步优化图形美观度，或将其与后端数据动态绑定（悬停展示数据）。
*
*保留此代码，作为项目技术演进的一个里程碑。
*/
//以下是原有的代码...
cat > static/js/radar-chart.js << 'EOF'
//static/js/radar-chart.js
function drawRadarChart(canvasId, categories, values, title) {
    const canvas = document.getElementById(canvasId);
    if (!canvas || ! canvas.getContext) return;
    const ctx = canvas.getContext('2d');
    const width = canvas.width;
    const height = canvas.height;
    const centerX = width / 2;
    const centerY = height / 2;
    const radius = Math.min(centerX, centerY)*0.85;
    const count = values.lenth;
    //清除画布
    ctx.clearRect(0,0,width,height);
    //绘制网格线和轴
    ctx.strokeStyle = '#ddd';
    ctx.lineWidth = 1;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    //绘制同心圆
    for (let i=1;i <=3; i++){
        ctx.beginPath();
        ctx.arc(centerX +radius*i/3,0,Math.PI *2);
        ctx.stroke();
    }
    //绘制轴线和标签
    for (let i = 0;i<count;i++){
        const angle = Math.PI*2*i/count-Math.PI/2;
        const x =centerX + radius*Math.cos(angle);
        const y =centerY + radius*Math.sin(angle);
        //标签
        const labelX = centerX + (radius + 20)*Math.cos(angle);
        const labelY = centerY + (radius + 20)*Math.sin(angle);
        ctx.fillText(categories[i], labelX, labelY);
        //轴线
        ctx.beginPath();
        ctx.moveTo(centerX, centerY);
        ctx.lineTo(x, y);
        ctx.stroke();
    }    
    //绘制数据多边形
    ctx.fillStyle = 'rgba(100, 149, 237, 0.2)';
    ctx.strokeStyle = 'cornflowerblue';
    ctx.lineWidth = 2;
    ctx.beginPath();
    for (let i = 0;i < count;i++){
        const angle = Math.PI*2*i/count - Math.PI/2;
        const valueRadius = radius*values[i];
        const x = centerX + valueRadius * Math.cos(angle);
        const y =centerY + valueRadius * Math.sin(angle);
        if (i === 0){
            ctx.moveto(x, y);
        } else {
            ctx.lineTo(x, y);
        }
    }
    ctx.closePath();
    ctx.fill();
    ctx.stroke();
    //绘制数据点
    for (let i = 0; i < count; i++){
        const angle = Math.PI*2*i/count - Math.PI/2;
        const valueRadius = radius*values[i];
        const x = centerX + valueRadius * Math.cos(angle);        
        const y =centerY + valueRadius * Math.sin(angle);
        ctx.beginPath();
        ctx.arc(x,y,4,0,Math.PI*2);
        ctx.fillStyle = 'cornflowerblue';
        ctx.fill();
    }
    //绘制标题
    ctx.fillStyle = '#333';
    ctx.font = 'bold 16px Arial';
    ctx.fillText(title, centerX, 30);
}
EOF
