# SF-INT Professor Demo Quick Reference

## 🎯 Demo Script (5-7 minutes)

### 1. Introduction (1 min)
- "Today I'll demonstrate SF-INT, a simplified implementation of the research paper 'An Integrated Solution for High-efficiency In-band Network Telemetry'"
- "The key innovation is constant packet size using register-based telemetry storage"

### 2. Run Demonstration Script (2-3 min)
```bash
./demonstrate.sh
```
- Shows project structure
- Runs Python simulation
- Explains P4 code
- Covers topology and control plane

### 3. Key Points to Emphasize (2-3 min)
- **Problem**: Traditional INT packets grow, causing MTU issues
- **Solution**: SF-INT keeps packets constant size using switch registers
- **Logic**: Store previous telemetry → Forward new telemetry
- **Benefits**: Scalable, hardware-efficient, no packet growth

### 4. Live Q&A Preparation (1-2 min)
- Be ready to show specific code sections
- Explain why we used simplified approach
- Discuss how this relates to the full research paper

## 🔧 Backup Commands (if demo script fails)

### Show Logic Demo
```bash
python3 demo.py
```

### Show P4 Code Structure
```bash
head -20 p4src/sfint.p4
grep -A 10 "SF-INT logic" p4src/sfint.p4
```

### Show Topology
```bash
cat topology/topo.py
```

## 📊 Key Metrics to Mention

- **Packet Size**: Constant (unlike traditional INT)
- **Telemetry Records**: Always 1 per packet
- **Register Usage**: 1024 entries for packet IDs
- **Switches**: 3-hop linear topology
- **Headers**: Custom SF-INT (packet_id, node_id, hop_latency)

## ❓ Anticipated Questions

**Q: Why simplified?**
A: "Focus on core innovation - constant packet size. Full paper has complex rule tables we omitted for clarity."

**Q: How does it scale?**
A: "Register-based storage scales with hardware. No packet size limits like traditional INT."

**Q: Real deployment?**
A: "This P4 code runs on programmable switches like Tofino. Our demo uses BMv2 software switch."

**Q: Performance impact?**
A: "Minimal - just register read/write operations, no packet modification overhead."

## 🎪 Demo Flow Tips

1. **Start Strong**: Run demo.py immediately to show working logic
2. **Visual Aids**: Use the presentation markdown for slides
3. **Code Walkthrough**: Have P4 code ready to show on screen
4. **End with Benefits**: Reiterate why this solves a real problem
5. **Be Confident**: Know the core logic cold (store-and-forward)

## 🛠️ Emergency Backup

If everything fails, you can:
1. Show the demo.py output (logic works)
2. Explain P4 code verbally
3. Show project structure
4. Discuss the research paper concept
5. Present the benefits conceptually

## ✅ Success Checklist

- [ ] Demo script runs smoothly
- [ ] Python simulation shows correct logic
- [ ] Can explain P4 code structure
- [ ] Know the 3-step SF-INT process
- [ ] Can contrast with traditional INT
- [ ] Have answers for common questions

**Remember**: The core value is demonstrating the innovative concept of constant packet size through register-based storage. Even if the full P4 environment doesn't run, the logic demonstration proves the concept works!