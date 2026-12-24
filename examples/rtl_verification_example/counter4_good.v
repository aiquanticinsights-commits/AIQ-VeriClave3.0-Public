// counter4_good.v — Known-good 4-bit up counter with synchronous reset
// Synthetic example data for AIQ-VeriClave-SDK documentation
// Revision: 1.0

`timescale 1ns / 1ps

module counter4_good #(
    parameter WIDTH = 4
) (
    input  wire clk,
    input  wire rst_n,
    output wire [WIDTH-1:0] count
);

    reg [WIDTH-1:0] count_reg;

    always @(posedge clk) begin
        if (!rst_n) begin
            count_reg <= {WIDTH{1'b0}};
        end else begin
            count_reg <= count_reg + 1'b1;
        end
    end

    assign count = count_reg;

endmodule