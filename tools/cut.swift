import Vision
import CoreImage
import AppKit
let a = CommandLine.arguments
let url = URL(fileURLWithPath: a[1]); let out = URL(fileURLWithPath: a[2])
guard let ci = CIImage(contentsOf: url, options: [.applyOrientationProperty: true]) else { print("noimg"); exit(1) }
let h = VNImageRequestHandler(ciImage: ci)
let r = VNGenerateForegroundInstanceMaskRequest()
try h.perform([r])
guard let res = r.results?.first else { print("nofg"); exit(1) }
let buf = try res.generateMaskedImage(ofInstances: res.allInstances, from: h, croppedToInstancesExtent: true)
let img = CIImage(cvPixelBuffer: buf)
let ctx = CIContext()
try ctx.writePNGRepresentation(of: img, to: out, format: .RGBA8, colorSpace: CGColorSpace(name: CGColorSpace.sRGB)!)
print("ok", img.extent.size)
