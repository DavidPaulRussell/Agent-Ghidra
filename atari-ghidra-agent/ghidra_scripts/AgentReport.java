// Produces a bounded, machine-readable report for the local agent.
// @category Analysis
import ghidra.app.util.headless.HeadlessScript;
import ghidra.app.decompiler.DecompInterface;
import ghidra.app.decompiler.DecompileResults;
import ghidra.program.model.listing.*;
import ghidra.program.model.symbol.*;
import java.io.*;
import java.nio.charset.StandardCharsets;

public class AgentReport extends HeadlessScript {
    private String q(Object value) {
        if (value == null) return "null";
        String s = value.toString(); StringBuilder b = new StringBuilder("\"");
        for (int i=0; i<s.length(); i++) {
            char c=s.charAt(i);
            switch(c) {
                case '"': b.append("\\\""); break;
                case '\\': b.append("\\\\"); break;
                case '\n': b.append("\\n"); break;
                case '\r': b.append("\\r"); break;
                case '\t': b.append("\\t"); break;
                default: if(c<32) b.append(String.format("\\u%04x", (int)c)); else b.append(c);
            }
        }
        return b.append('"').toString();
    }
    @Override public void run() throws Exception {
        String[] args=getScriptArgs();
        if (currentProgram == null || args.length != 1) throw new IllegalArgumentException("program and output required");
        try (PrintWriter out=new PrintWriter(new OutputStreamWriter(new FileOutputStream(args[0]), StandardCharsets.UTF_8))) {
            out.print("{\"schema\":\"ghidra-agent-report/1\",\"program\":{");
            out.print("\"name\":"+q(currentProgram.getName())+",\"format\":"+q(currentProgram.getExecutableFormat()));
            out.print(",\"language\":"+q(currentProgram.getLanguageID())+",\"compiler\":"+q(currentProgram.getCompilerSpec().getCompilerSpecID()));
            out.print(",\"image_base\":"+q(currentProgram.getImageBase())+",\"analysis_timed_out\":"+analysisTimeoutOccurred()+"},");
            out.print("\"memory_blocks\":["); boolean first=true; int blocks=0;
            for (var block: currentProgram.getMemory().getBlocks()) {
                if(blocks++>=256) break;
                if(!first) out.print(','); first=false;
                out.print("{\"name\":"+q(block.getName())+",\"start\":"+q(block.getStart())+",\"end\":"+q(block.getEnd())+",\"read\":"+block.isRead()+",\"write\":"+block.isWrite()+",\"execute\":"+block.isExecute()+"}");
            }
            out.print("],\"memory_blocks_truncated\":"+(blocks>256)+",\"external_symbols\":[");
            first=true; int symbols=0;
            SymbolIterator syms=currentProgram.getSymbolTable().getExternalSymbols();
            while(syms.hasNext()) { Symbol s=syms.next(); if(symbols++>=512) break;
                if(!first) out.print(','); first=false;
                out.print("{\"name\":"+q(s.getName(true))+",\"address\":"+q(s.getAddress())+"}");
            }
            out.print("],\"external_symbols_truncated\":"+(symbols>512)+",\"functions\":[");
            DecompInterface decompiler=new DecompInterface();
            if(!decompiler.openProgram(currentProgram)) throw new IOException("decompiler could not open program");
            try {
                FunctionIterator it=currentProgram.getFunctionManager().getFunctions(true); first=true; int n=0;
                while(it.hasNext() && !monitor.isCancelled()) {
                    Function f=it.next(); if(n++>=40) break;
                    if(!first) out.print(','); first=false;
                    DecompileResults r=decompiler.decompileFunction(f, 10, monitor);
                    String code=r.decompileCompleted() && r.getDecompiledFunction()!=null ? r.getDecompiledFunction().getC() : null;
                    boolean clipped=code!=null && code.length()>20000;
                    if(clipped) code=code.substring(0,20000);
                    out.print("{\"name\":"+q(f.getName(true))+",\"entry\":"+q(f.getEntryPoint())+",\"body_addresses\":"+f.getBody().getNumAddresses()+",\"signature\":"+q(f.getSignature())+",\"decompiled\":"+q(code)+",\"decompile_error\":"+q(r.getErrorMessage())+",\"code_truncated\":"+clipped+"}");
                }
                out.print("],\"functions_truncated\":"+(n>40)+",\"function_count\":"+currentProgram.getFunctionManager().getFunctionCount()+"}");
            } finally { decompiler.dispose(); }
            if(out.checkError()) throw new IOException("report write failed");
        }
    }
}
