fn main() -> std::io::Result<()> {
    if std::env::var("CARGO_CFG_TARGET_OS").as_deref() == Ok("windows") {
        println!("cargo:rerun-if-changed=../celgrina.manifest");
        winresource::WindowsResource::new()
            .set_manifest_file("../celgrina.manifest")
            .set("ProductName", "Celgrina")
            .set("FileDescription", "Celgrina command line")
            .set("CompanyName", "Celgrina contributors")
            .set("OriginalFilename", "celgrina-cli.exe")
            .set("InternalName", "celgrina-cli")
            .compile()?;
    }
    Ok(())
}
