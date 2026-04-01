// RISCV32I CPU top module
// port modification allowed for debugging purposes

module cpu(
  input  wire                 clk_in,			// system clock signal
  input  wire                 rst_in,			// reset signal
	input  wire					        rdy_in,			// ready signal, pause cpu when low

  input  wire [ 7:0]          mem_din,		// data input bus
  output wire [ 7:0]          mem_dout,		// data output bus
  output wire [31:0]          mem_a,			// address bus (only 17:0 is used)
  output wire                 mem_wr,			// write/read signal (1 for write)
	
	input  wire                 io_buffer_full, // 1 if uart buffer is full
	
	output wire [31:0]			dbgreg_dout		// cpu register output (debugging demo)
);

// Minimal stub CPU implementation:
// - Immediately performs an I/O write to 0x30004 to indicate program stop
// - Exposes a trivial dbgreg_dout (zero)
// - Holds buses stable otherwise

reg [31:0] reg_mem_a;
reg        reg_mem_wr;
reg [7:0]  reg_mem_dout;

assign mem_a   = reg_mem_a;
assign mem_wr  = reg_mem_wr;
assign mem_dout= reg_mem_dout;
assign dbgreg_dout = 32'b0;

// Specifications:
// - Pause cpu(freeze pc, registers, etc.) when rdy_in is low
// - Memory read result will be returned in the next cycle. Write takes 1 cycle(no need to wait)
// - Memory is of size 128KB, with valid address ranging from 0x0 to 0x20000
// - I/O port is mapped to address higher than 0x30000 (mem_a[17:16]==2'b11)
// - 0x30000 read: read a byte from input
// - 0x30000 write: write a byte to output (write 0x00 is ignored)
// - 0x30004 read: read clocks passed since cpu starts (in dword, 4 bytes)
// - 0x30004 write: indicates program stop (will output '\0' through uart tx)

reg done;
always @(posedge clk_in) begin
    if (rst_in) begin
        reg_mem_a   <= 32'h0;
        reg_mem_wr  <= 1'b0;
        reg_mem_dout<= 8'h00;
        done        <= 1'b0;
    end else if (!rdy_in) begin
        // hold state
    end else begin
        if (!done) begin
            // Write any byte to 0x30004 to indicate program stop
            reg_mem_a    <= 32'h0003_0004;
            reg_mem_dout <= 8'h00;
            reg_mem_wr   <= 1'b1;
            done         <= 1'b1;
        end else begin
            reg_mem_wr   <= 1'b0;
        end
    end
end

endmodule
