# Adds PrivacyInfo.xcprivacy to the app target so it ships inside the bundle.
# Run from the repository root after `npx cap add ios`. Uses the xcodeproj gem that comes with CocoaPods.
require 'xcodeproj'
require 'fileutils'
proj_path = 'ios/App/App.xcodeproj'
dest = 'ios/App/App/PrivacyInfo.xcprivacy'
FileUtils.cp('PrivacyInfo.xcprivacy', dest)
project = Xcodeproj::Project.open(proj_path)
target = project.targets.find { |t| t.name == 'App' } || project.targets.first
group = project.main_group['App'] || project.main_group
unless group.files.any? { |f| f.path == 'PrivacyInfo.xcprivacy' }
  ref = group.new_file('PrivacyInfo.xcprivacy')
  target.resources_build_phase.add_file_reference(ref)
  project.save
end
puts 'ok  privacy manifest added to the App target'
