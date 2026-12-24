// tb_counter4_good.v — Testbench for counter4_good (expects PASS)
// Synthetic example data for AIQ-VeriClave-SDK documentation

`timescale 1ns / 1ps

module tb_counter4_good #(
    parameter WIDTH = 4
) (
    output wire [WIDTH-1:0] count
);

    reg [WIDTH-1:0] expected;
    reg errors;
    reg clk;
    reg rst_n;

    counter4_good #(.WIDTH(WIDTH)) dut (
        .clk(clk),
        .rst_n(rst_n),
        .count(count)
    );

    initial clk = 0;
    always #5 clk = ~clk;

    initial begin
        rst_n = 0;
        expected = 1;
        errors = 0;

        #12 rst_n = 1;

        repeat (10) begin
            @(posedge clk);
            #1;
            if (count !== expected) begin
                $display("ERROR at time %0t: count=%0d expected=%0d", $time, count, expected);
                errors = errors + 1;
            end
            expected = expected + 1'b1;
        end

        if (errors == 0) begin
            $display("TB_RESULT: PASS");
            $finish(0);
        end else begin
            $display("TB_RESULT: FAIL (%0d errors)", errors);
            $finish(1);
        end
    end

endmodule